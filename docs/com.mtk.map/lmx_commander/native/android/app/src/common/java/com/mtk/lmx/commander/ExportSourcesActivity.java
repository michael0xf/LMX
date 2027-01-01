package com.mtk.lmx.commander;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.ShortcutInfo;
import android.content.pm.ShortcutManager;
import android.net.Uri;
import android.os.Bundle;
import android.widget.TextView;
import android.widget.Toast;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.Collections;
import java.util.Enumeration;
import java.util.Locale;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import java.util.zip.ZipOutputStream;

/** Save the packaged sources on request, without unpacking them on startup. */
public final class ExportSourcesActivity extends Activity {
    private static final String ID = "lmx-sources";
    private static final int SAVE = 1;

    private static String label(String en, String ru) {
        return "ru".equals(Locale.getDefault().getLanguage()) ? ru : en;
    }

    public static void addShortcut(Activity app) {
        ShortcutManager manager = app.getSystemService(ShortcutManager.class);
        if (manager == null) return;
        try {
            for (ShortcutInfo item : manager.getDynamicShortcuts())
                if (ID.equals(item.getId())) return;
            Intent intent = new Intent(app, ExportSourcesActivity.class).setAction(Intent.ACTION_VIEW);
            ShortcutInfo shortcut = new ShortcutInfo.Builder(app, ID)
                    .setShortLabel(label("Save sources", "Исходники"))
                    .setIntent(intent).build();
            manager.addDynamicShortcuts(Collections.singletonList(shortcut));
        } catch (IllegalStateException | SecurityException ignored) {
            // Shortcuts may be unavailable until the profile is unlocked.
        }
    }

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        TextView status = new TextView(this);
        status.setPadding(40, 32, 40, 32);
        status.setText(label("Saving sources…", "Сохранение исходников…"));
        setContentView(status);
        if (state == null) {
            Intent save = new Intent(Intent.ACTION_CREATE_DOCUMENT)
                    .addCategory(Intent.CATEGORY_OPENABLE).setType("application/zip")
                    .putExtra(Intent.EXTRA_TITLE, getPackageName() + "-sources.zip");
            startActivityForResult(save, SAVE);
        }
    }

    @Override protected void onActivityResult(int request, int result, Intent data) {
        super.onActivityResult(request, result, data);
        if (request != SAVE || result != RESULT_OK || data == null || data.getData() == null) {
            finish();
            return;
        }
        Uri destination = data.getData();
        new Thread(() -> {
            try {
                writeArchive(destination);
                done(label("Sources saved", "Исходники сохранены"));
            } catch (IOException | SecurityException e) {
                done(label("Could not save sources", "Не удалось сохранить исходники"));
            }
        }, "LMX source export").start();
    }

    private void done(String message) {
        runOnUiThread(() -> {
            Toast.makeText(this, message, Toast.LENGTH_LONG).show();
            finish();
        });
    }

    private void writeArchive(Uri destination) throws IOException {
        try (ZipFile apk = new ZipFile(getApplicationInfo().sourceDir);
             OutputStream out = getContentResolver().openOutputStream(destination)) {
            if (out == null) throw new IOException("No output stream");
            try (ZipOutputStream zip = new ZipOutputStream(out)) {
                zip.setLevel(1);
                byte[] buffer = new byte[65536];
                Enumeration<? extends ZipEntry> files = apk.entries();
                while (files.hasMoreElements()) {
                    ZipEntry file = files.nextElement();
                    String path = file.getName();
                    if (file.isDirectory() || !(path.startsWith("assets/core/")
                            || path.startsWith("assets/LMX-Tool/")
                            || path.startsWith("assets/licenses/")
                            || path.startsWith("assets/loader/")
                            || path.equals("assets/lmx.lmx"))) continue;
                    zip.putNextEntry(new ZipEntry(path.substring("assets/".length())));
                    java.nio.file.Path working = new java.io.File(getFilesDir(), "data/lmx.lmx").toPath();
                    boolean current = path.equals("assets/lmx.lmx") && java.nio.file.Files.isRegularFile(
                            working, java.nio.file.LinkOption.NOFOLLOW_LINKS);
                    try (InputStream in = current
                            ? java.nio.file.Files.newInputStream(working, java.nio.file.LinkOption.NOFOLLOW_LINKS)
                            : apk.getInputStream(file)) {
                        int n;
                        while ((n = in.read(buffer)) != -1) zip.write(buffer, 0, n);
                    }
                    zip.closeEntry();
                }
            }
        }
    }
}
