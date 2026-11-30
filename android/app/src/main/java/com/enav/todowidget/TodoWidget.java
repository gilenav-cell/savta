package com.enav.todowidget;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.widget.RemoteViews;

import org.json.JSONArray;
import org.json.JSONObject;

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;

public class TodoWidget extends AppWidgetProvider {
    static final String ACTION_TOGGLE = "com.enav.todowidget.TOGGLE";
    static final String ACTION_REFRESH = "com.enav.todowidget.REFRESH";
    static final String EXTRA_ID = "item_id";

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        Updater.schedule(c);
        for (int id : ids) draw(c, m, id);
        m.notifyAppWidgetViewDataChanged(ids, R.id.list);
    }

    static int[] allIds(Context c) {
        return AppWidgetManager.getInstance(c).getAppWidgetIds(new ComponentName(c, TodoWidget.class));
    }

    /** Redraws every widget and reloads the list. */
    static void refreshAll(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        int[] ids = allIds(c);
        for (int id : ids) draw(c, m, id);
        m.notifyAppWidgetViewDataChanged(ids, R.id.list);
    }

    private static PendingIntent openApp(Context c, String suffix, int req) {
        Intent i = Store.ready(c)
                ? new Intent(Intent.ACTION_VIEW, Uri.parse(Store.APP_URL + suffix))
                : new Intent(c, MainActivity.class);
        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        return PendingIntent.getActivity(c, req, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static void draw(Context c, AppWidgetManager m, int id) {
        RemoteViews rv = new RemoteViews(c.getPackageName(), R.layout.widget);
        Intent svc = new Intent(c, TodoService.class);
        svc.putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id);
        svc.setData(Uri.parse(svc.toUri(Intent.URI_INTENT_SCHEME)));
        rv.setRemoteAdapter(R.id.list, svc);
        rv.setEmptyView(R.id.list, R.id.empty);
        rv.setTextViewText(R.id.empty, Store.ready(c) ? "All clear" : "Open the \"To-do widget\" app once to finish setup");

        Intent t = new Intent(c, ToggleActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_NO_ANIMATION);
        rv.setPendingIntentTemplate(R.id.list, PendingIntent.getActivity(c, 100 + id, t,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_MUTABLE));

        rv.setOnClickPendingIntent(R.id.open, openApp(c, "", 1));
        Intent add = new Intent(c, EditActivity.class).putExtra(EditActivity.EXTRA_MODE, EditActivity.MODE_ADD).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        rv.setOnClickPendingIntent(R.id.add, PendingIntent.getActivity(c, 2, add, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        Intent r = new Intent(c, TodoWidget.class).setAction(ACTION_REFRESH);
        rv.setOnClickPendingIntent(R.id.refresh, PendingIntent.getBroadcast(c, 3, r,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        m.updateAppWidget(id, rv);
    }

    /** Updates the "N open" line without rebuilding the widget. */
    static void showCount(Context c, String text) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        for (int id : allIds(c)) {
            RemoteViews rv = new RemoteViews(c.getPackageName(), R.layout.widget);
            rv.setTextViewText(R.id.count, text);
            m.partiallyUpdateAppWidget(id, rv);
        }
    }

    @Override
    public void onReceive(Context c, Intent intent) {
        super.onReceive(c, intent);
        String a = intent.getAction();
        if (ACTION_REFRESH.equals(a)) {
            showCount(c, "Refreshing…");
            refreshAll(c);
        } else if (ACTION_TOGGLE.equals(a)) {
            final String itemId = intent.getStringExtra(EXTRA_ID);
            if (itemId == null) return;
            Store.pending.add(itemId);
            AppWidgetManager.getInstance(c).notifyAppWidgetViewDataChanged(allIds(c), R.id.list);
            final PendingResult done = goAsync();
            final Context app = c.getApplicationContext();
            new Thread(() -> {
                try {
                    SimpleDateFormat f = new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSS'Z'", Locale.US);
                    f.setTimeZone(TimeZone.getTimeZone("UTC"));
                    JSONObject fields = new JSONObject().put("done", true).put("done_at", f.format(new Date()));
                    Store.post(app, new JSONArray().put(Store.setOp(itemId, fields)));
                } catch (Exception e) {
                    showCount(app, "That didn't save. Tap ↻ to try again.");
                } finally {
                    Store.pending.remove(itemId);
                    AppWidgetManager.getInstance(app).notifyAppWidgetViewDataChanged(allIds(app), R.id.list);
                    done.finish();
                }
            }).start();
        }
    }
}
