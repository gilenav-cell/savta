package com.enav.todowidget;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;

/**
 * Invisible hop for taps on widget items. A tick on the box goes straight to the widget;
 * a tap on the words opens the small editor over the home screen.
 */
public class ToggleActivity extends Activity {
    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        Intent in = getIntent();
        if (EditActivity.MODE_EDIT.equals(in.getStringExtra(EditActivity.EXTRA_MODE))) {
            startActivity(new Intent(this, EditActivity.class).putExtras(in));
        } else {
            sendBroadcast(new Intent(this, TodoWidget.class).setAction(TodoWidget.ACTION_TOGGLE)
                    .putExtra(TodoWidget.EXTRA_ID, in.getStringExtra(TodoWidget.EXTRA_ID)));
        }
        finish();
        overridePendingTransition(0, 0);
    }
}
