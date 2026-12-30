package com.mtk.lmx.commander;

import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.app.Activity;

import org.libsdl.app.SDLActivity;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashSet;
import java.util.List;

/**
 * Installed launchable applications, the same catalogue ClearShell builds
 * with queryIntentActivities(ACTION_MAIN / CATEGORY_LAUNCHER).
 */
public final class AppCatalog {
    private static String[] labels = new String[0];
    private static String[] packages = new String[0];

    private AppCatalog() {}

    public static synchronized int refresh() {
        Activity activity = SDLActivity.getContext();
        if (activity == null) {
            labels = new String[0];
            packages = new String[0];
            return 0;
        }
        PackageManager pm = activity.getPackageManager();
        Intent main = new Intent(Intent.ACTION_MAIN, null);
        main.addCategory(Intent.CATEGORY_LAUNCHER);
        List<ResolveInfo> found = pm.queryIntentActivities(main, 0);
        ArrayList<String[]> rows = new ArrayList<>();
        HashSet<String> seen = new HashSet<>();
        String self = activity.getPackageName();
        for (ResolveInfo info : found) {
            if (info.activityInfo == null || info.activityInfo.applicationInfo == null) {
                continue;
            }
            String pack = info.activityInfo.applicationInfo.packageName;
            if (pack == null || pack.equals(self) || !seen.add(pack)) {
                continue;
            }
            Intent launch = pm.getLaunchIntentForPackage(pack);
            if (launch == null) {
                continue;
            }
            CharSequence label = info.loadLabel(pm);
            String name = label == null ? pack : label.toString().trim();
            if (name.isEmpty()) {
                name = pack;
            }
            rows.add(new String[] { name, pack });
        }
        Collections.sort(rows, new Comparator<String[]>() {
            @Override
            public int compare(String[] a, String[] b) {
                int byName = a[0].compareToIgnoreCase(b[0]);
                return byName != 0 ? byName : a[1].compareTo(b[1]);
            }
        });
        labels = new String[rows.size()];
        packages = new String[rows.size()];
        for (int i = 0; i < rows.size(); ++i) {
            labels[i] = rows.get(i)[0];
            packages[i] = rows.get(i)[1];
        }
        return labels.length;
    }

    public static synchronized int count() {
        return labels.length;
    }

    public static synchronized String label(int index) {
        return index >= 0 && index < labels.length ? labels[index] : "";
    }

    public static synchronized String pack(int index) {
        return index >= 0 && index < packages.length ? packages[index] : "";
    }

    public static synchronized boolean launch(String pack) {
        if (pack == null || pack.isEmpty()) {
            return false;
        }
        Activity activity = SDLActivity.getContext();
        if (activity == null) {
            return false;
        }
        Intent intent = activity.getPackageManager().getLaunchIntentForPackage(pack);
        if (intent == null) {
            return false;
        }
        intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        try {
            activity.startActivity(intent);
            return true;
        } catch (RuntimeException e) {
            return false;
        }
    }
}
