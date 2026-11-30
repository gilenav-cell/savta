package com.enav.todowidget;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.text.InputType;
import android.util.TypedValue;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.Spinner;
import android.widget.TextView;

import org.json.JSONArray;
import org.json.JSONObject;

import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import java.util.TimeZone;

/** Small pop-up over the home screen for adding or editing a to-do (or jotting a note) from the widget. */
public class EditActivity extends Activity {
    static final String EXTRA_MODE = "mode", EXTRA_TEXT = "text", EXTRA_CAT = "cat";
    static final String MODE_TOGGLE = "toggle", MODE_EDIT = "edit", MODE_ADD = "add";
    private static final String NOTE = "__note__";

    private final Handler ui = new Handler(Looper.getMainLooper());
    private final List<String> catIds = new ArrayList<>();
    private final List<String> catNames = new ArrayList<>();
    private EditText text;
    private Spinner cat;
    private TextView msg;
    private Button save, del;
    private boolean armed = false;
    private String mode, itemId, startCat;

    private int dp(int v) { return (int) TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v, getResources().getDisplayMetrics()); }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        Intent in = getIntent();
        mode = in.getStringExtra(EXTRA_MODE);
        itemId = in.getStringExtra(TodoWidget.EXTRA_ID);
        if (!MODE_EDIT.equals(mode)) mode = MODE_ADD;
        startCat = in.getStringExtra(EXTRA_CAT);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(20), dp(18), dp(20), dp(14));

        TextView title = new TextView(this);
        title.setText(MODE_EDIT.equals(mode) ? "Edit to-do" : "Add");
        title.setTextSize(20);
        title.setPadding(0, 0, 0, dp(10));

        text = new EditText(this);
        text.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES | InputType.TYPE_TEXT_FLAG_MULTI_LINE);
        text.setHint("What needs doing?");
        text.setMinLines(1); text.setMaxLines(6);
        if (MODE_EDIT.equals(mode)) { String t = in.getStringExtra(EXTRA_TEXT); text.setText(t == null ? "" : t); text.setSelection(text.getText().length()); }

        cat = new Spinner(this);

        msg = new TextView(this);
        msg.setTextSize(13);
        msg.setPadding(0, dp(6), 0, 0);
        msg.setVisibility(View.GONE);

        LinearLayout row = new LinearLayout(this);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setPadding(0, dp(12), 0, 0);
        save = new Button(this); save.setText(MODE_EDIT.equals(mode) ? "Save" : "Add");
        Button cancel = new Button(this); cancel.setText("Cancel");
        del = new Button(this); del.setText("Delete");
        View gap = new View(this);
        row.addView(save); row.addView(cancel);
        row.addView(gap, new LinearLayout.LayoutParams(0, 1, 1f));
        if (MODE_EDIT.equals(mode)) row.addView(del);

        root.addView(title);
        root.addView(text, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        root.addView(cat, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        root.addView(msg);
        root.addView(row, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        setContentView(root);
        getWindow().setLayout((int) (getResources().getDisplayMetrics().widthPixels * 0.92), WindowManager.LayoutParams.WRAP_CONTENT);
        getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_STATE_VISIBLE);
        text.requestFocus();

        cancel.setOnClickListener(v -> finish());
        save.setOnClickListener(v -> doSave());
        del.setOnClickListener(v -> doDelete());
        loadCats();
    }

    /** Categories from the last sync (refreshed in the background if there is none). */
    private void loadCats() {
        fillCats(Store.cached(this));
        if (catIds.isEmpty()) new Thread(() -> {
            try { String body = Store.fetch(this).toString(); ui.post(() -> fillCats(body)); }
            catch (Exception e) { ui.post(() -> showMsg("Couldn't load categories. Check your connection.")); }
        }).start();
    }

    private void fillCats(String body) {
        catIds.clear(); catNames.clear();
        try {
            JSONArray cats = new JSONObject(body).getJSONArray("cats");
            JSONArray h = cats.getJSONArray(0);
            int cId = -1, cName = -1, cOrder = -1, cDel = -1;
            for (int i = 0; i < h.length(); i++) {
                String n = h.getString(i).trim();
                if (n.equals("id")) cId = i; else if (n.equals("name")) cName = i; else if (n.equals("order")) cOrder = i; else if (n.equals("deleted")) cDel = i;
            }
            List<String[]> list = new ArrayList<>();
            for (int i = 1; i < cats.length(); i++) {
                JSONArray r = cats.getJSONArray(i);
                String id = r.optString(cId, "").trim();
                if (id.isEmpty() || "TRUE".equalsIgnoreCase(r.optString(cDel, ""))) continue;
                list.add(new String[]{id, r.optString(cName, ""), r.optString(cOrder, "0")});
            }
            list.sort((a, b) -> Double.compare(num(a[2]), num(b[2])));
            for (String[] x : list) { catIds.add(x[0]); catNames.add(x[1].isEmpty() ? "Untitled" : x[1]); }
        } catch (Exception ignored) {}
        if (MODE_ADD.equals(mode)) { catIds.add(NOTE); catNames.add("Note (no checkbox)"); }
        ArrayAdapter<String> a = new ArrayAdapter<>(this, android.R.layout.simple_spinner_dropdown_item, catNames);
        cat.setAdapter(a);
        int pick = startCat != null ? catIds.indexOf(startCat) : -1;
        if (pick < 0) for (int i = 0; i < catNames.size(); i++) if (catNames.get(i).toLowerCase(Locale.US).replaceAll("[^a-z]", "").equals("todo")) { pick = i; break; }
        if (pick >= 0) cat.setSelection(pick);
    }

    private static double num(String s) { try { return Double.parseDouble(s.trim()); } catch (Exception e) { return 0; } }
    private static String now() { SimpleDateFormat f = new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSS'Z'", Locale.US); f.setTimeZone(TimeZone.getTimeZone("UTC")); return f.format(new Date()); }
    private static String uid(String p) { return p + Long.toString(System.currentTimeMillis(), 36) + Integer.toString((int) (Math.random() * 1679616), 36); }

    private void showMsg(String s) { msg.setText(s); msg.setVisibility(View.VISIBLE); }

    private void doSave() {
        String t = text.getText().toString().trim();
        if (t.isEmpty()) { showMsg("Type something first."); return; }
        int i = cat.getSelectedItemPosition();
        if (i < 0 || i >= catIds.size()) { showMsg("Pick a category."); return; }
        String c = catIds.get(i);
        JSONArray ops = new JSONArray();
        try {
            String ts = now();
            long order = System.currentTimeMillis();
            if (NOTE.equals(c)) {
                ops.put(new JSONObject().put("tab", "notes").put("type", "append").put("values", new JSONArray().put(uid("n")).put("'" + t).put(ts).put(ts).put(false)));
            } else if (MODE_ADD.equals(mode)) {
                ops.put(new JSONObject().put("tab", "items").put("type", "append").put("values", new JSONArray().put(uid("t")).put("'" + t.replaceAll("\\s+", " ")).put(c).put(false).put("").put(ts).put(order).put(false)));
            } else {
                JSONObject f = new JSONObject().put("text", "'" + t.replaceAll("\\s+", " ")).put("category", c);
                if (startCat == null || !startCat.equals(c)) f.put("order", order);
                ops.put(Store.setOp(itemId, f));
            }
        } catch (Exception e) { showMsg("Something went wrong."); return; }
        send(ops);
    }

    private void doDelete() {
        if (!armed) { armed = true; del.setText("Tap again"); ui.postDelayed(() -> { armed = false; del.setText("Delete"); }, 4000); return; }
        try { send(new JSONArray().put(Store.setOp(itemId, new JSONObject().put("deleted", true)))); } catch (Exception e) { showMsg("Something went wrong."); }
    }

    private void send(JSONArray ops) {
        save.setEnabled(false); del.setEnabled(false);
        showMsg("Saving…");
        new Thread(() -> {
            try {
                Store.post(this, ops);
                ui.post(() -> { TodoWidget.refreshAll(this); finish(); });
            } catch (Exception e) {
                ui.post(() -> { save.setEnabled(true); del.setEnabled(true); showMsg("That didn't save. Check your connection and try again."); });
            }
        }).start();
    }
}
