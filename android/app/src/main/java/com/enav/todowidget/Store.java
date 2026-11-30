package com.enav.todowidget;

import android.content.Context;
import android.content.SharedPreferences;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.HashSet;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Talks to the Morning Board to-do sheet through the Apps Script bridge. */
final class Store {
    static final String APP_URL = "https://gilenav-cell.github.io/savta/todo/";
    /** Items ticked on the widget that are still saving, hidden from the list meanwhile. */
    static final Set<String> pending = Collections.synchronizedSet(new HashSet<>());

    private static SharedPreferences prefs(Context c) { return c.getSharedPreferences("todo", Context.MODE_PRIVATE); }
    /** Built in at Gil's request so the widget needs no setup. */
    static final String DEFAULT_KEY = "29u7N3mQmFOmAE8vy5PEYtlC49vKAgM5";
    static String key(Context c) { String k = prefs(c).getString("k", ""); return k.isEmpty() ? DEFAULT_KEY : k; }
    static String bridge(Context c) { String u = prefs(c).getString("u", ""); return u.isEmpty() ? DEFAULT_BRIDGE : u; }
    static boolean ready(Context c) { return !key(c).isEmpty() && !bridge(c).isEmpty(); }

    /** Your Apps Script bridge. Not secret on its own; the key is what unlocks it. */
    static final String DEFAULT_BRIDGE = "AKfycbzFZUD-AxfgTe1Oa-ha-1EPLibBD4cdNbtA8CR_0qTWRBFMSe_fXuvCJLsImb2QDbAMig";

    /** Accepts the setup link in any form (or just the key). Returns false if no key is found. */
    static boolean saveLink(Context c, String link) {
        String s = link == null ? "" : link.trim();
        Matcher k = Pattern.compile("k(?:=|%3D)([A-Za-z0-9_-]{20,})").matcher(s);
        Matcher u = Pattern.compile("(AKfy[A-Za-z0-9_-]{20,})").matcher(s);
        String key = k.find() ? k.group(1) : (s.matches("[A-Za-z0-9_-]{20,40}") ? s : null);
        if (key == null) return false;
        prefs(c).edit().putString("k", key).putString("u", u.find() ? u.group(1) : DEFAULT_BRIDGE).apply();
        return true;
    }

    static String cached(Context c) { return prefs(c).getString("cache", ""); }

    private static String api(Context c) { return "https://script.google.com/macros/s/" + bridge(c) + "/exec"; }

    private static String readAll(InputStream in) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] b = new byte[8192]; int n;
        while ((n = in.read(b)) > 0) out.write(b, 0, n);
        return out.toString("UTF-8");
    }

    private static JSONObject check(Context c, String body) throws Exception {
        JSONObject o = new JSONObject(body);
        if (o.has("error")) throw new Exception(o.getString("error"));
        prefs(c).edit().putString("cache", body).putLong("at", System.currentTimeMillis()).apply();
        return o;
    }

    /** Fetches the list. Runs on a background thread. */
    static JSONObject fetch(Context c) throws Exception {
        URL url = new URL(api(c) + "?k=" + URLEncoder.encode(key(c), "UTF-8") + "&t=" + System.currentTimeMillis());
        HttpURLConnection h = (HttpURLConnection) url.openConnection();
        h.setInstanceFollowRedirects(true);
        h.setConnectTimeout(15000); h.setReadTimeout(20000);
        try (InputStream in = h.getInputStream()) { return check(c, readAll(in)); }
        finally { h.disconnect(); }
    }

    /** Sends changes. Apps Script answers a POST with a redirect that must be followed with a GET. */
    static JSONObject post(Context c, JSONArray ops) throws Exception {
        JSONObject body = new JSONObject().put("k", key(c)).put("ops", ops);
        HttpURLConnection h = (HttpURLConnection) new URL(api(c)).openConnection();
        h.setRequestMethod("POST");
        h.setInstanceFollowRedirects(false);
        h.setDoOutput(true);
        h.setConnectTimeout(15000); h.setReadTimeout(30000);
        h.setRequestProperty("Content-Type", "text/plain;charset=utf-8");
        try (OutputStream o = h.getOutputStream()) { o.write(body.toString().getBytes(StandardCharsets.UTF_8)); }
        int code = h.getResponseCode();
        String loc = h.getHeaderField("Location");
        if (code >= 300 && code < 400 && loc != null) {
            h.disconnect();
            h = (HttpURLConnection) new URL(loc).openConnection();
            h.setConnectTimeout(15000); h.setReadTimeout(20000);
        }
        try (InputStream in = h.getInputStream()) { return check(c, readAll(in)); }
        finally { h.disconnect(); }
    }

    static JSONObject setOp(String id, JSONObject fields) throws Exception {
        return new JSONObject().put("tab", "items").put("type", "set").put("id", id).put("fields", fields);
    }
}
