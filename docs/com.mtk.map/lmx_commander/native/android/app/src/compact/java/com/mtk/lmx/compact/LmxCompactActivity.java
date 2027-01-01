package com.mtk.lmx.compact;

import android.app.Activity;
import android.app.Service;
import android.content.ComponentName;
import android.content.Intent;
import android.content.ServiceConnection;
import android.os.Bundle;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.IBinder;
import android.os.Looper;
import android.os.Message;
import android.os.Messenger;
import android.os.RemoteException;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public class LmxCompactActivity extends Activity {
    private static native void nativeHome(String home);
    private static native String nativeRun(String[] args);

    // The loader writes to stdout and stderr. Only the private service may
    // redirect those descriptors, never the process rendering this Activity.
    public static final class Loader extends Service {
        static {
            System.loadLibrary("lmx");
            System.loadLibrary("main");
        }

        private final HandlerThread worker = new HandlerThread("LMX Compact");
        private Messenger commands;

        @Override public void onCreate() {
            super.onCreate();
            worker.start();
            commands = new Messenger(new Handler(worker.getLooper(), request -> {
                String text;
                // A previous service instance may still be finishing a request.
                synchronized (Loader.class) {
                    nativeHome(getFilesDir().getAbsolutePath());
                    text = nativeRun(request.getData().getStringArray("args"));
                }
                Message result = Message.obtain();
                result.getData().putString("output", text);
                try {
                    request.replyTo.send(result);
                } catch (RemoteException ignored) {
                    // The calling Activity went away while the command ran.
                }
                return true;
            }));
        }

        @Override public IBinder onBind(Intent intent) {
            return commands.getBinder();
        }

        @Override public void onDestroy() {
            worker.quitSafely();
            super.onDestroy();
        }
    }

    private TextView output;
    private LinearLayout buttons;
    private Messenger commands;
    private boolean bound;

    private void showResult(String text) {
        output.setText(text);
        for (int i = 0; i < buttons.getChildCount(); i++)
            buttons.getChildAt(i).setEnabled(commands != null);
    }

    private final Messenger replies = new Messenger(new Handler(Looper.getMainLooper(), result -> {
        if (bound) showResult(result.getData().getString("output"));
        return true;
    }));

    private final ServiceConnection connection = new ServiceConnection() {
        @Override public void onServiceConnected(ComponentName name, IBinder binder) {
            commands = new Messenger(binder);
            runCommand(new String[] {"check"});
        }

        @Override public void onServiceDisconnected(ComponentName name) {
            commands = null;
            showResult("LMX Compact: loader disconnected.");
        }
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        com.mtk.lmx.commander.ExportSourcesActivity.addShortcut(this);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        int pad = (int) (12 * getResources().getDisplayMetrics().density);
        root.setPadding(pad, pad, pad, pad);

        buttons = new LinearLayout(this);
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
        showResult("...");
        bound = bindService(new Intent(this, Loader.class), connection, BIND_AUTO_CREATE);
        if (!bound) showResult("LMX Compact: cannot start the loader.");
    }

    @Override protected void onDestroy() {
        if (bound) unbindService(connection);
        bound = false;
        super.onDestroy();
    }

    private Button commandButton(String label, final String[] args) {
        Button button = new Button(this);
        button.setText(label);
        button.setOnClickListener(v -> runCommand(args));
        return button;
    }

    private void runCommand(String[] args) {
        output.setText("...");
        for (int i = 0; i < buttons.getChildCount(); i++)
            buttons.getChildAt(i).setEnabled(false);
        Message request = Message.obtain();
        request.getData().putStringArray("args", args);
        request.replyTo = replies;
        try {
            commands.send(request);
        } catch (RemoteException e) {
            showResult("LMX Compact: " + e);
        }
    }
}
