package com.mtk.lmx.commander;

import android.content.Context;
import android.os.Build;
import android.os.Environment;
import android.os.storage.StorageManager;
import android.os.storage.StorageVolume;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Comparator;

/** Candidate paths for the native Roots worker. No prompts or UI callbacks. */
final class AndroidRoots {
    private static final String[] PUBLIC_DIRS = {
        Environment.DIRECTORY_ALARMS, Environment.DIRECTORY_DCIM,
        Environment.DIRECTORY_DOCUMENTS, Environment.DIRECTORY_DOWNLOADS,
        Environment.DIRECTORY_MOVIES, Environment.DIRECTORY_MUSIC,
        Environment.DIRECTORY_NOTIFICATIONS, Environment.DIRECTORY_PICTURES,
        Environment.DIRECTORY_PODCASTS, Environment.DIRECTORY_RINGTONES
    };

    private static boolean mounted(String state) {
        return Environment.MEDIA_MOUNTED.equals(state)
            || Environment.MEDIA_MOUNTED_READ_ONLY.equals(state);
    }

    @SuppressWarnings("deprecation")
    static byte[][] snapshot(Context context) {
        // HOME comes from the native launcher (files/data). Keep the other
        // private shortcut inside this edition's sandbox, as in ClearShell.
        ArrayList<byte[]> paths = new ArrayList<>();
        File history = new File(context.getDataDir(), "history");
        if (history.isDirectory() || history.mkdir()) {
            paths.add(history.getAbsolutePath().getBytes(StandardCharsets.UTF_8));
        }
        ArrayList<File> volumes = new ArrayList<>();
        try {
            StorageManager storage = context.getSystemService(StorageManager.class);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && storage != null) {
                for (StorageVolume volume : storage.getStorageVolumes()) {
                    if (!mounted(volume.getState())) continue;
                    File root = volume.getDirectory();
                    if (root != null) volumes.add(root);
                }
            } else if (mounted(Environment.getExternalStorageState())) {
                // Android 10 has no public StorageVolume.getDirectory().
                volumes.add(Environment.getExternalStorageDirectory());
            }
        } catch (SecurityException denied) {
            // Scoped storage may still permit individual public directories.
        }
        volumes.sort(Comparator.comparing(File::getName, String.CASE_INSENSITIVE_ORDER));
        for (File root : volumes) {
            paths.add(root.getAbsolutePath().getBytes(StandardCharsets.UTF_8));
        }
        // Only the paths before the separator are navigation boundaries.
        // A public folder entered from its volume must still go up normally.
        paths.add(null);
        if (mounted(Environment.getExternalStorageState())) {
            for (String name : PUBLIC_DIRS) {
                File dir = Environment.getExternalStoragePublicDirectory(name);
                paths.add(dir.getAbsolutePath().getBytes(StandardCharsets.UTF_8));
            }
        }
        return paths.toArray(new byte[paths.size()][]);
    }

    private AndroidRoots() {}
}
