package com.enav.todowidget;

import android.app.job.JobParameters;
import android.app.job.JobService;

/** Twice-daily background check for a newer widget build. */
public class UpdateJob extends JobService {
    @Override
    public boolean onStartJob(JobParameters params) {
        new Thread(() -> { Updater.check(getApplicationContext()); jobFinished(params, false); }).start();
        return true;
    }
    @Override
    public boolean onStopJob(JobParameters params) { return true; }
}
