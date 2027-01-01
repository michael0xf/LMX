package com.mtk.lmx.compact;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.Service;
import android.content.ActivityNotFoundException;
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
import android.text.SpannableString;
import android.text.Spanned;
import android.text.method.LinkMovementMethod;
import android.text.style.ClickableSpan;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.io.File;
import java.io.IOException;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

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

    private static final int SAVE = 1;
    private String[] pending;
    private TextView output;
    private static final Pattern MODULE = Pattern.compile(
            "(?m)^([a-zA-Z0-9_.+@-]+ [a-zA-Z0-9_.+-]+)  (?:app|tool|c99|lmx)  ");
    private LinearLayout buttons, actions;
    private EditText selection;
    private ScrollView scroll;
    private Messenger commands;
    private boolean bound;

    private void showResult(String text) {
        SpannableString rows = new SpannableString(text);
        Matcher match = MODULE.matcher(text);
        while (match.find()) {
            String row = match.group(1);
            rows.setSpan(new ClickableSpan() {
                @Override public void onClick(View view) {
                    selection.setText(row);
                    selection.setSelection(row.length());
                }
            }, match.start(1), match.end(1), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        }
        output.setText(rows);
        scroll.scrollTo(0, 0);
        setReady(commands != null);
    }

    private void setReady(boolean ready) {
        selection.setEnabled(ready);
        for (LinearLayout bar : new LinearLayout[] {buttons, actions}) {
            for (int i = 0; i < bar.getChildCount(); i++)
                bar.getChildAt(i).setEnabled(ready);
        }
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
        if (savedInstanceState != null) pending = savedInstanceState.getStringArray("save");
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

        selection = new EditText(this);
        selection.setHint("Select a row or enter name@platform version");
        selection.setSingleLine(true);
        root.addView(selection);

        actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.addView(commandButton("Update", new String[] {"install", "list", "--online", "--yes"}));
        for (String label : new String[] {"Plan", "Install", "Remove", "Save"}) {
            Button button = new Button(this);
            button.setText(label);
            button.setOnClickListener(v -> moduleCommand(label));
            actions.addView(button);
        }
        for (int i = 0; i < actions.getChildCount(); i++) {
            ((Button)actions.getChildAt(i)).setTextSize(13);
            ((Button)actions.getChildAt(i)).setAllCaps(false);
            View button = actions.getChildAt(i);
            button.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
            button.setPadding(2, button.getPaddingTop(), 2, button.getPaddingBottom());
        }
        root.addView(actions);

        output = new TextView(this);
        output.setTextIsSelectable(true);
        output.setMovementMethod(LinkMovementMethod.getInstance());
        output.setTypeface(android.graphics.Typeface.MONOSPACE);
        scroll = new ScrollView(this);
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

    private void moduleCommand(String label) {
        String[] row = selection.getText().toString().trim().split("\\s+");
        if (row.length != 2 || !row[0].matches("[a-zA-Z0-9_.+@-]{1,193}")
                || !row[1].matches("[a-zA-Z0-9_.+-]{1,96}")) {
            selection.setError("Choose a module and version from install list");
            return;
        }
        if (label.equals("Save")) {
            try {
                File file = ModuleDownload.find(getFilesDir(), row[0], row[1]);
                pending = new String[] {row[0], row[1], file.getName()};
                startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT)
                        .addCategory(Intent.CATEGORY_OPENABLE).setType("application/octet-stream")
                        .putExtra(Intent.EXTRA_TITLE, file.getName()), SAVE);
            } catch (IOException | ActivityNotFoundException | SecurityException e) {
                pending = null;
                showResult(e.getMessage() == null ? "Could not save file." : e.getMessage());
            }
            return;
        }
        if (label.equals("Plan")) {
            runCommand(new String[] {"install", "add", row[0], row[1], "--online"});
            return;
        }
        boolean remove = label.equals("Remove");
        String[] args = remove
                ? new String[] {"install", "remove", row[0], row[1], "--yes"}
                : new String[] {"install", "add", row[0], row[1], "--online", "--yes"};
        new AlertDialog.Builder(this).setTitle(remove ? "Remove installed module?" : "Download and install?")
                .setMessage(row[0] + " " + row[1])
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton(label, (dialog, which) -> runCommand(args)).show();
    }

    @Override protected void onSaveInstanceState(Bundle state) {
        super.onSaveInstanceState(state);
        state.putStringArray("save", pending);
    }

    @Override protected void onActivityResult(int request, int result, Intent data) {
        super.onActivityResult(request, result, data);
        if (request != SAVE) return;
        String[] row = pending;
        pending = null;
        if (row == null || result != RESULT_OK || data == null || data.getData() == null) return;
        setReady(false);
        output.setText("Checking and saving " + row[2]);
        new Thread(() -> {
            try {
                File file = ModuleDownload.find(getFilesDir(), row[0], row[1]);
                if (!file.getName().equals(row[2])) throw new IOException("The selected module changed.");
                ModuleDownload.save(file, () -> getContentResolver().openOutputStream(data.getData()));
                runOnUiThread(() -> showResult("Saved " + row[2]));
            } catch (IOException | SecurityException e) {
                runOnUiThread(() -> showResult("Cannot save " + row[2] + " · " + e.getMessage()));
            }
        }, "LMX module export").start();
    }

    private void runCommand(String[] args) {
        if (commands == null) return;
        output.setText("...");
        setReady(false);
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
