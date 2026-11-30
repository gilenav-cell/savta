package com.enav.todowidget;

import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;
import android.widget.RemoteViewsService;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class TodoService extends RemoteViewsService {
    @Override
    public RemoteViewsFactory onGetViewFactory(Intent intent) { return new Factory(getApplicationContext()); }

    static final class Row {
        final boolean section; final String text; final String id; final String cat;
        Row(boolean section, String text, String id, String cat) { this.section = section; this.text = text; this.id = id; this.cat = cat; }
    }

    static final class Factory implements RemoteViewsFactory {
        private final Context c;
        private List<Row> rows = new ArrayList<>();
        Factory(Context c) { this.c = c; }

        @Override public void onCreate() {}
        @Override public void onDestroy() {}

        private static int col(JSONArray head, String name) throws Exception {
            for (int i = 0; i < head.length(); i++) if (name.equals(head.getString(i).trim())) return i;
            return -1;
        }
        private static String cell(JSONArray r, int i) { return i < 0 || i >= r.length() ? "" : r.optString(i, ""); }
        private static boolean yes(String s) { return "TRUE".equalsIgnoreCase(s.trim()); }
        private static double num(String s) { try { return Double.parseDouble(s.trim()); } catch (Exception e) { return 0; } }

        @Override
        public void onDataSetChanged() {
            if (!Store.ready(c)) { rows = new ArrayList<>(); return; }
            JSONObject data;
            String note;
            try { data = Store.fetch(c); note = null; }
            catch (Exception e) {
                note = "Offline · showing last list";
                try { data = new JSONObject(Store.cached(c)); } catch (Exception x) { rows = new ArrayList<>(); TodoWidget.showCount(c, "Couldn't reach your sheet"); return; }
            }
            try { build(data, note); } catch (Exception e) { TodoWidget.showCount(c, "Couldn't read your list"); }
        }

        private void build(JSONObject data, String note) throws Exception {
            JSONArray cats = data.getJSONArray("cats"), items = data.getJSONArray("items");
            JSONArray ch = cats.getJSONArray(0), ih = items.getJSONArray(0);
            int cId = col(ch, "id"), cName = col(ch, "name"), cOrder = col(ch, "order"), cDel = col(ch, "deleted");
            int iId = col(ih, "id"), iText = col(ih, "text"), iCat = col(ih, "category"), iDone = col(ih, "done"), iOrder = col(ih, "order"), iDel = col(ih, "deleted");

            List<String[]> catList = new ArrayList<>();
            Map<String, String> names = new HashMap<>();
            for (int i = 1; i < cats.length(); i++) {
                JSONArray r = cats.getJSONArray(i);
                String id = cell(r, cId).trim();
                if (id.isEmpty() || yes(cell(r, cDel))) continue;
                catList.add(new String[]{id, cell(r, cName), cell(r, cOrder)});
                names.put(id, cell(r, cName));
            }
            catList.sort(Comparator.comparingDouble(a -> num(a[2])));

            Map<String, List<String[]>> byCat = new HashMap<>();
            int open = 0;
            for (int i = 1; i < items.length(); i++) {
                JSONArray r = items.getJSONArray(i);
                String id = cell(r, iId).trim();
                if (id.isEmpty() || yes(cell(r, iDel)) || yes(cell(r, iDone)) || Store.pending.contains(id)) continue;
                String cat = cell(r, iCat);
                if (!names.containsKey(cat)) cat = "";
                byCat.computeIfAbsent(cat, k -> new ArrayList<>()).add(new String[]{id, cell(r, iText), cell(r, iOrder)});
                open++;
            }
            List<Row> out = new ArrayList<>();
            List<String[]> order = new ArrayList<>(catList);
            order.add(new String[]{"", "Other", "0"});
            for (String[] cat : order) {
                List<String[]> list = byCat.get(cat[0]);
                if (list == null || list.isEmpty()) continue;
                list.sort(Comparator.comparingDouble(a -> num(a[2])));
                out.add(new Row(true, cat[1].isEmpty() ? "Untitled" : cat[1], null, null));
                for (String[] it : list) out.add(new Row(false, it[1], it[0], cat[0]));
            }
            rows = out;
            TodoWidget.showCount(c, note != null ? note : open + " open · tap to open full screen");
        }

        @Override public int getCount() { return rows.size(); }

        @Override
        public RemoteViews getViewAt(int position) {
            if (position >= rows.size()) return null;
            Row r = rows.get(position);
            if (r.section) {
                RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.section);
                v.setTextViewText(R.id.name, r.text);
                return v;
            }
            RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.item);
            v.setTextViewText(R.id.text, r.text);
            // Box ticks it off; the words open the small editor over the home screen.
            v.setOnClickFillInIntent(R.id.box, new Intent().putExtra(TodoWidget.EXTRA_ID, r.id).putExtra(EditActivity.EXTRA_MODE, EditActivity.MODE_TOGGLE));
            v.setOnClickFillInIntent(R.id.text, new Intent().putExtra(TodoWidget.EXTRA_ID, r.id).putExtra(EditActivity.EXTRA_MODE, EditActivity.MODE_EDIT)
                    .putExtra(EditActivity.EXTRA_TEXT, r.text).putExtra(EditActivity.EXTRA_CAT, r.cat));
            return v;
        }

        @Override public RemoteViews getLoadingView() { return null; }
        @Override public int getViewTypeCount() { return 2; }
        @Override public long getItemId(int position) { return position; }
        @Override public boolean hasStableIds() { return false; }
    }
}
