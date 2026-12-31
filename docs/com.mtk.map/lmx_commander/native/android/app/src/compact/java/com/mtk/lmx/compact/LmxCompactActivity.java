package com.mtk.lmx.compact;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public class LmxCompactActivity extends Activity {
    static {
        System.loadLibrary("lmx");
        System.loadLibrary("main");
    }

    private native void nativeHome(String home);
    private native String nativeRun(String[] args);

    // Each loader call temporarily captures process-wide stdout and stderr.
    private static final java.util.concurrent.ExecutorService worker =
            java.util.concurrent.Executors.newSingleThreadExecutor();
    private TextView output;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        com.mtk.lmx.commander.ExportSourcesActivity.addShortcut(this);
        worker.execute(() -> nativeHome(getFilesDir().getAbsolutePath()));

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        int pad = (int) (12 * getResources().getDisplayMetrics().density);
        root.setPadding(pad, pad, pad, pad);

        LinearLayout buttons = new LinearLayout(this);
        buttons.setOrientation(LinearLayout.HORIZONTAL);
        buttons.addView(commandButton("check", new String[] {"check"}));
        buttons.addView(commandButton("about", new String[] {"about"}));
        buttons.addView(commandButton("install list", new String[] {"install", "list"}));
        root.addView(buttons);

        output = new TextView(this);
        output.setTextIsSelectable(true);
        output.setTypeface(android.graphics.Typeface.MONOSPACE);
        ScrollView scroll = new ScrollView(this);
        scroll.addView(output);
        root.addView(scroll, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));
        setContentView(root);
        runCommand(new String[] {"check"});
    }

    private Button commandButton(String label, final String[] args) {
        Button button = new Button(this);
        button.setText(label);
        button.setOnClickListener(v -> runCommand(args));
        return button;
    }

    private void runCommand(String[] args) {
        output.setText("...");
        worker.execute(() -> {
            String text = nativeRun(args);
            runOnUiThread(() -> output.setText(text));
        });
    }
}
