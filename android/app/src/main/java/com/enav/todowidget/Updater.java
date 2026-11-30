package com.enav.todowidget;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.job.JobInfo;
import android.app.job.JobScheduler;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.os.Build;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;

/**
 * Keeps the widget app up to date by itself: checks the GitHub release twice a day and installs a
 * newer build. Android asks for one confirmation the first time; after that it updates quietly.
 */
final class Updater {
    static final String BASE = "https://github.com/gilenav-cell/savta/releases/download/todo-widget/";
    static final int JOB_ID = 77;
    static final String CHANNEL = "updates";

    static void schedule(Context c) {
        JobScheduler js = c.getSystemService(JobScheduler.class);
        if (js == null || js.getPendingJob(JOB_ID) != null) return;
        js.schedule(new JobInfo.Builder(JOB_ID, new ComponentName(c, UpdateJob.class))
                .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
                .setPeriodic(12L * 60 * 60 * 1000)
                .setPersisted(true)
                .build());
    }

    static long installed(Context c) {
        try { return c.getPackageManager().getPackageInfo(c.getPackageName(), 0).getLongVersionCode(); }
        catch (Exception e) { return Long.MAX_VALUE; }
    }

    private static HttpURLConnection open(String url) throws Exception {
        HttpURLConnection h = (HttpURLConnection) new URL(url).openConnection();
        h.setInstanceFollowRedirects(true);
        h.setConnectTimeout(20000); h.setReadTimeout(60000);
        for (int i = 0; i < 5; i++) {
            int code = h.getResponseCode();
            if (code < 300 || code >= 400) break;
            String loc = h.getHeaderField("Location");
            h.disconnect();
            h = (HttpURLConnection) new URL(new URL(url), loc).openConnection();
            h.setConnectTimeout(20000); h.setReadTimeout(60000);
        }
        return h;
    }

    static long remote() throws Exception {
        HttpURLConnection h = open(BASE + "version.txt?t=" + System.currentTimeMillis());
        try (InputStream in = h.getInputStream()) {
            byte[] b = new byte[64]; int n = in.read(b);
            return Long.parseLong(new String(b, 0, Math.max(n, 0), "UTF-8").trim());
        } finally { h.disconnect(); }
    }

    /** Returns a short status line. Runs on a background thread. */
    static synchronized String check(Context c) {
        try {
            long r = remote(), l = installed(c);
            if (r <= l) return "Up to date (version 1." + l + ")";
            File apk = new File(c.getCacheDir(), "update.apk");
            HttpURLConnection h = open(BASE + "todo-widget.apk?t=" + System.currentTimeMillis());
            try (InputStream in = h.getInputStream(); OutputStream out = new FileOutputStream(apk)) {
                byte[] buf = new byte[65536]; int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
            } finally { h.disconnect(); }
            install(c, apk);
            return "Installing version 1." + r + "…";
        } catch (Exception e) {
            return "Couldn't check for updates right now.";
        }
    }

    private static void install(Context c, File apk) throws Exception {
        PackageInstaller pi = c.getPackageManager().getPackageInstaller();
        PackageInstaller.SessionParams p = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
        p.setAppPackageName(c.getPackageName());
        if (Build.VERSION.SDK_INT >= 31) p.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
        int id = pi.createSession(p);
        try (PackageInstaller.Session s = pi.openSession(id)) {
            try (OutputStream out = s.openWrite("base.apk", 0, apk.length()); InputStream in = new FileInputStream(apk)) {
                byte[] buf = new byte[65536]; int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                s.fsync(out);
            }
            Intent done = new Intent(c, UpdateReceiver.class);
            PendingIntent pend = PendingIntent.getBroadcast(c, id, done, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_MUTABLE);
            s.commit(pend.getIntentSender());
        }
    }

    /** Fallback when Android wants a tap: a notification that opens the confirmation. */
    static void askToConfirm(Context c, Intent confirm) {
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        if (nm == null) return;
        nm.createNotificationChannel(new NotificationChannel(CHANNEL, "Updates", NotificationManager.IMPORTANCE_DEFAULT));
        confirm.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pi = PendingIntent.getActivity(c, 5, confirm, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        Notification n = new Notification.Builder(c, CHANNEL)
                .setSmallIcon(android.R.drawable.stat_sys_download_done)
                .setContentTitle("To-do widget update ready")
                .setContentText("Tap to finish updating.")
                .setContentIntent(pi).setAutoCancel(true).build();
        nm.notify(1, n);
    }
}
