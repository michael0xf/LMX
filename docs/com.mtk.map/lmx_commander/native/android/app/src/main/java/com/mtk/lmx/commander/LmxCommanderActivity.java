package com.mtk.lmx.commander;

import android.Manifest;
import android.app.role.RoleManager;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.os.Build;
import android.os.Bundle;
import android.os.Looper;
import android.os.SystemClock;
import android.provider.Settings;
import android.util.AtomicFile;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.inputmethod.InputMethodManager;
import android.widget.Toast;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.LinkOption;
import java.util.ArrayList;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

import com.mtk.shell.AppPermissionsActivity;

import org.libsdl.app.SDLActivity;

/**
 * Same startup permission path as ClearShell: request the startup runtime
 * permissions, then open the permissions screen when anything the manifest
 * asked for is still denied. The HOME filter lets this activity become the
 * default shell the same way ClearShell does.
 */
public class LmxCommanderActivity extends SDLActivity {
    private static final String[] STARTUP_PERMISSIONS = new String[] {
            Manifest.permission.CAMERA,
            Manifest.permission.READ_CONTACTS
    };
    private static final int REQUEST_STARTUP_PERMISSIONS = 100;
    private static final int REQUEST_HOME_ROLE = 103;
    private static boolean startupPermissionsChecked;
    private boolean movingToHomeTask;
    private volatile boolean foreground;
    private volatile CountDownLatch exitFrame;

    // SDL's item worker only needs the application context.
    public int[] lmxItemIcon(byte[] key, int kind, int side) {
        return ItemIcons.load(getApplicationContext(), key, kind, side);
    }

    public boolean lmxItemAction(byte[] value, int action) {
        if (action == 0) return SystemOpen.open(this, value);
        String pack = new String(value, java.nio.charset.StandardCharsets.UTF_8);
        try {
            if (action == 3) {
                openOwnPermissions();
                return true;
            }
            if (getPackageManager().getLaunchIntentForPackage(pack) == null) return false;
            if (action == 1) {
                startActivity(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS,
                        android.net.Uri.fromParts("package", pack, null)));
            } else if (action == 2) {
                startActivity(new Intent(this, AppPermissionsActivity.class)
                        .putExtra(AppPermissionsActivity.EXTRA_PACKAGE_NAME, pack));
            } else return false;
            return true;
        } catch (ActivityNotFoundException | SecurityException unavailable) {
            return false;
        }
    }

    // Called once, on the native SDL thread, after unsaved-work guards.
    // Wait only for the first draw. A paused Activity must never need a
    // frame from its own event loop in order to finish native shutdown.
    public boolean lmxShowExit(int[] colors) {
        if (!foreground || Looper.myLooper() == Looper.getMainLooper()) return false;
        CountDownLatch frame = new CountDownLatch(1);
        exitFrame = frame;
        try {
            if (!foreground) return false;
            runOnUiThread(() -> {
                if (!foreground || isFinishing() || isDestroyed() || exitFrame != frame) {
                    frame.countDown();
                    return;
                }
                int fill = ViewGroup.LayoutParams.MATCH_PARENT;
                addContentView(new ExitOverlay(colors, frame), new ViewGroup.LayoutParams(fill, fill));
            });
            // Bound the wait if a surface disappears between posting and drawing.
            return frame.await(250, TimeUnit.MILLISECONDS) && foreground;
        } catch (InterruptedException interrupted) {
            Thread.currentThread().interrupt();
            return false;
        } finally {
            exitFrame = null;
        }
    }

    private final class ExitOverlay extends View {
        private static final String LABEL = "Завершение работы…";
        private final Paint ink = new Paint();
        private final int[] colors;
        private final CountDownLatch frame;
        private long start = -1;

        ExitOverlay(int[] colors, CountDownLatch frame) {
            super(LmxCommanderActivity.this);
            this.colors = colors;
            this.frame = frame;
            setClickable(true);
            setContentDescription(LABEL);
            ink.setTextAlign(Paint.Align.CENTER);
        }

        @Override
        protected void onDraw(Canvas canvas) {
            long now = SystemClock.uptimeMillis();
            boolean first = start < 0;
            if (first) start = now;
            int phase = (int)(((now - start) / 75) % 8);
            float unit = Math.min(getResources().getDisplayMetrics().density,
                    Math.min(getWidth() / 240f, getHeight() / 132f));
            float cx = getWidth() / 2f, cy = getHeight() / 2f;
            canvas.drawColor(0x88000c27);
            ink.setColor(0xff001764);
            canvas.drawRect(cx - 116*unit, cy - 60*unit, cx + 116*unit, cy + 60*unit, ink);
            for (int i = 0; i < 8; ++i) {
                int age = (phase + 8 - i) % 8;
                double angle = i * Math.PI / 4;
                ink.setColor(colors[age]);
                canvas.drawCircle(cx + 23*unit*(float)Math.sin(angle),
                        cy - 14*unit - 23*unit*(float)Math.cos(angle), (6 - .5f*age)*unit, ink);
            }
            ink.setColor(colors[0]);
            ink.setTextSize(17*unit);
            canvas.drawText(LABEL, cx, cy + 40*unit, ink);
            if (first) {
                Log.i("LMX", "Exit overlay: first frame");
                post(frame::countDown);
            }
            postInvalidateDelayed(75);
        }
    }

    // The window port requests a fixed axis. No sensor listener or restart.
    public void lmxSetPortrait(boolean portrait) {
        runOnUiThread(() -> setRequestedOrientation(portrait
                ? android.content.pm.ActivityInfo.SCREEN_ORIENTATION_PORTRAIT
                : android.content.pm.ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE));
    }

    public boolean lmxHasTouchscreen() {
        return getPackageManager().hasSystemFeature(PackageManager.FEATURE_TOUCHSCREEN);
    }

    // SDL supplies the current window width in pixels, including in split screen.
    // The logical density is only an estimate when the panel reports invalid DPI.
    public float lmxHorizontalDpi() {
        android.util.DisplayMetrics metrics = getResources().getDisplayMetrics();
        float dpi = metrics.xdpi;
        return dpi >= 30 && dpi <= 1600 ? dpi : metrics.densityDpi;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        installProgramGraph();
        super.onCreate(savedInstanceState);
        ExportSourcesActivity.addShortcut(this);
        hideSystemKeyboard();
        if (moveToHomeTaskIfNeeded()) {
            return;
        }
        checkPermissions();
    }

    @Override
    protected String[] getLibraries() {
        return new String[] { "SDL3", "nc_image", "main" };
    }

    private void hideSystemKeyboard() {
        InputMethodManager imm = (InputMethodManager) getSystemService(INPUT_METHOD_SERVICE);
        if (imm != null && getWindow() != null) {
            imm.hideSoftInputFromWindow(getWindow().getDecorView().getWindowToken(), 0);
        }
    }

    // An edited graph is program state. Seed only on first use and replace
    // an earlier factory graph on upgrade only if it has never been edited.
    private void installProgramGraph() {
        File data = new File(getFilesDir(), "data");
        File file = new File(data, "lmx.lmx");
        AtomicFile graph = new AtomicFile(file);
        android.content.SharedPreferences installed =
                getSharedPreferences("lmx-program", MODE_PRIVATE);
        FileOutputStream out = null;
        try {
            if (!data.mkdir() && !Files.isDirectory(data.toPath(), LinkOption.NOFOLLOW_LINKS)) {
                throw new IOException("Cannot open the LMX data directory");
            }
            long version = getPackageManager().getPackageInfo(getPackageName(), 0)
                    .getLongVersionCode();
            if (!ProgramGraph.seed(file.toPath(), version,
                    installed.getLong("version", -1), installed.getString("factory", null))) {
                installed.edit().putLong("version", version).apply();
                return;
            }
            String factory;
            try (InputStream in = getAssets().open("lmx.lmx")) {
                out = graph.startWrite();
                factory = ProgramGraph.copy(in, out);
            }
            graph.finishWrite(out);
            out = null;
            installed.edit().putLong("version", version).putString("factory", factory).apply();
        } catch (IOException | PackageManager.NameNotFoundException e) {
            if (out != null) graph.failWrite(out);
            Log.e("LMX", "Cannot install the Commander program graph", e);
        }
    }

    @Override
    protected void onPause() {
        foreground = false;
        CountDownLatch frame = exitFrame;
        if (frame != null) frame.countDown();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        foreground = true;
        hideSystemKeyboard();
        moveToHomeTaskIfNeeded();
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQUEST_STARTUP_PERMISSIONS) {
            getWindow().getDecorView().post(this::maybeOpenStartupPermissions);
        }
    }

    private void checkPermissions() {
        ArrayList<String> missing = new ArrayList<>();
        for (String permission : STARTUP_PERMISSIONS) {
            if (checkSelfPermission(permission) != PackageManager.PERMISSION_GRANTED) {
                missing.add(permission);
            }
        }
        if (!missing.isEmpty()) {
            requestPermissions(missing.toArray(new String[0]), REQUEST_STARTUP_PERMISSIONS);
            return;
        }
        getWindow().getDecorView().post(this::maybeOpenStartupPermissions);
    }

    private void maybeOpenStartupPermissions() {
        if (startupPermissionsChecked) {
            return;
        }
        startupPermissionsChecked = true;
        if (!AppPermissionsActivity.hasDeniedPermissionsForSelf(this)) {
            return;
        }
        openOwnPermissions();
    }

    private void openOwnPermissions() {
        Intent intent = new Intent(this, AppPermissionsActivity.class);
        intent.putExtra(AppPermissionsActivity.EXTRA_PACKAGE_NAME, getPackageName());
        startActivity(intent);
    }

    private boolean isDefaultHomeApp() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            RoleManager roleManager = getSystemService(RoleManager.class);
            if (roleManager != null && roleManager.isRoleAvailable(RoleManager.ROLE_HOME)) {
                return roleManager.isRoleHeld(RoleManager.ROLE_HOME);
            }
        }
        Intent homeIntent = new Intent(Intent.ACTION_MAIN);
        homeIntent.addCategory(Intent.CATEGORY_HOME);
        ResolveInfo home = getPackageManager().resolveActivity(homeIntent,
                PackageManager.MATCH_DEFAULT_ONLY);
        return home != null && home.activityInfo != null
                && getPackageName().equals(home.activityInfo.packageName);
    }

    boolean requestHomeRole() {
        if (isDefaultHomeApp()) {
            Toast.makeText(this, "LMX Commander is already the Home app", Toast.LENGTH_SHORT).show();
            return false;
        }
        Intent intent = null;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            RoleManager roleManager = getSystemService(RoleManager.class);
            if (roleManager != null && roleManager.isRoleAvailable(RoleManager.ROLE_HOME)) {
                intent = roleManager.createRequestRoleIntent(RoleManager.ROLE_HOME);
            }
        }
        if (intent == null) {
            intent = new Intent(Settings.ACTION_HOME_SETTINGS);
        }
        try {
            startActivityForResult(intent, REQUEST_HOME_ROLE);
            return true;
        } catch (ActivityNotFoundException e) {
            Toast.makeText(this, "Home app settings are not available on this device",
                    Toast.LENGTH_SHORT).show();
            return false;
        }
    }

    private boolean moveToHomeTaskIfNeeded() {
        if (movingToHomeTask) {
            return true;
        }
        Intent launchIntent = getIntent();
        if (!isDefaultHomeApp()
                || (launchIntent != null && launchIntent.hasCategory(Intent.CATEGORY_HOME))) {
            return false;
        }
        Intent homeIntent = new Intent(Intent.ACTION_MAIN)
                .addCategory(Intent.CATEGORY_HOME)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_RESET_TASK_IF_NEEDED);
        try {
            movingToHomeTask = true;
            startActivity(homeIntent);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.LOLLIPOP) {
                finishAndRemoveTask();
            } else {
                finish();
            }
            return true;
        } catch (ActivityNotFoundException e) {
            movingToHomeTask = false;
            return false;
        }
    }

    // Called from the Roots worker through SDL's JNI activity reference.
    public byte[][] lmxStorageRoots() {
        return AndroidRoots.snapshot(this);
    }
}
