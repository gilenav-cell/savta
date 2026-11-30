package com.enav.todowidget;

import android.app.Activity;
import android.content.ClipboardManager;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.text.InputType;
import android.util.TypedValue;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

/** One-time setup: paste the private to-do link so the widget can reach your sheet. */
public class MainActivity extends Activity {
    private TextView status;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        int pad = (int) TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, 20, getResources().getDisplayMetrics());
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(pad, pad * 2, pad, pad);

        TextView h = new TextView(this);
        h.setText("To-do widget");
        h.setTextSize(26);
        TextView p = new TextView(this);
        p.setText("Already connected. Long-press your home screen → Widgets → To-do and drag it out.");
        p.setTextSize(15);
        p.setPadding(0, pad / 2, 0, pad / 2);

        EditText link = new EditText(this);
        link.setHint("https://gilenav-cell.github.io/savta/todo/#k=…");
        link.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_URI);
        try {
            ClipboardManager cm = (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
            if (cm != null && cm.hasPrimaryClip() && cm.getPrimaryClip().getItemCount() > 0) {
                CharSequence t = cm.getPrimaryClip().getItemAt(0).getText();
                if (t != null && t.toString().contains("k=")) link.setText(t);
            }
        } catch (Exception ignored) {}

        Button save = new Button(this);
        save.setText("Save");
        status = new TextView(this);
        status.setTextSize(15);
        status.setPadding(0, pad / 2, 0, pad / 2);
        status.setText(Store.ready(this) ? "Set up. Your widget is connected." : "Not set up yet.");
        save.setOnClickListener(v -> connect(link.getText().toString()));

        Button open = new Button(this);
        open.setText("Open to-do full screen");
        open.setOnClickListener(v -> startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(Store.APP_URL))));

        root.addView(h); root.addView(p);
        root.addView(link, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView ver = new TextView(this);
        ver.setTextSize(12);
        ver.setPadding(0, pad, 0, 0);
        try { ver.setText("Version " + getPackageManager().getPackageInfo(getPackageName(), 0).versionName + " · updates itself"); } catch (Exception ignored) {}
        Button upd = new Button(this);
        upd.setText("Check for updates");
        upd.setOnClickListener(v -> { ver.setText("Checking…"); new Thread(() -> { String r = Updater.check(this); runOnUiThread(() -> ver.setText(r)); }).start(); });
        root.addView(save); root.addView(status); root.addView(open); root.addView(ver); root.addView(upd);
        setContentView(root);
        fromLink(getIntent());
        Updater.schedule(this);
        if (android.os.Build.VERSION.SDK_INT >= 33 && checkSelfPermission(android.Manifest.permission.POST_NOTIFICATIONS) != android.content.pm.PackageManager.PERMISSION_GRANTED)
            requestPermissions(new String[]{android.Manifest.permission.POST_NOTIFICATIONS}, 1);
    }

    static volatile boolean visible = false;
    @Override protected void onResume() { super.onResume(); visible = true; }
    @Override protected void onPause() { super.onPause(); visible = false; }

    @Override
    protected void onNewIntent(Intent i) { super.onNewIntent(i); fromLink(i); }

    /** The "Connect widget" button in the To-do app opens mbtodo://setup?k=… here. */
    private void fromLink(Intent i) {
        if (i != null && i.getData() != null && "mbtodo".equals(i.getData().getScheme())) connect(i.getData().toString());
    }

    private void connect(String text) {
        if (Store.saveLink(this, text)) {
            status.setText("Connected. Now add the widget: long-press your home screen → Widgets → To-do.");
            Toast.makeText(this, "Widget connected", Toast.LENGTH_LONG).show();
            TodoWidget.refreshAll(this);
        } else {
            status.setText("Couldn't find the key in that. Paste the whole link from Claude.");
            Toast.makeText(this, "No key found", Toast.LENGTH_LONG).show();
        }
    }
}
