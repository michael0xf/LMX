package com.mtk.lmx.commander;

import android.app.Activity;
import android.content.ContentProvider;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.database.MatrixCursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;
import android.provider.OpenableColumns;
import android.system.Os;
import android.system.OsConstants;
import android.system.StructStat;
import android.util.LruCache;
import android.webkit.MimeTypeMap;

import java.io.File;
import java.io.FileDescriptor;
import java.io.FileNotFoundException;
import java.nio.ByteBuffer;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.UUID;

/** Read-only files selected explicitly from the row menu. Android grants the
 * chosen viewer temporary access to one URI, without exposing a directory. */
public final class SystemOpen extends ContentProvider {
    private static final LruCache<Uri, Selection> FILES = new LruCache<>(32);
    private static final String[] COLUMNS = {OpenableColumns.DISPLAY_NAME, OpenableColumns.SIZE};

    private static final class Selection {
        final File file;
        final StructStat stat;
        final String mime;

        Selection(File file, StructStat stat) {
            this.file = file;
            this.stat = stat;
            String name = file.getName();
            int dot = name.lastIndexOf('.');
            String type = dot < 0 ? null : MimeTypeMap.getSingleton()
                    .getMimeTypeFromExtension(name.substring(dot + 1).toLowerCase(Locale.ROOT));
            mime = type == null ? "application/octet-stream" : type;
        }
    }

    static boolean open(Activity activity, byte[] path) {
        if (activity == null || activity.isFinishing() || activity.isDestroyed()
                || path == null || path.length == 0 || path.length > 8192) return false;
        Uri uri = null;
        try {
            String value = StandardCharsets.UTF_8.newDecoder().decode(ByteBuffer.wrap(path)).toString();
            if (!value.startsWith("/") || value.indexOf('\0') >= 0) return false;
            StructStat stat = Os.lstat(value);
            if (!OsConstants.S_ISREG(stat.st_mode)) return false;
            File file = new File(value).getCanonicalFile();
            String absolute = file.getPath();
            if (absolute.startsWith("/proc/") || absolute.startsWith("/sys/")
                    || absolute.startsWith("/dev/") || !file.canRead()) return false;
            Selection item = new Selection(file, stat);
            uri = new Uri.Builder().scheme("content").authority(activity.getPackageName() + ".files")
                    .appendPath(UUID.randomUUID().toString()).appendPath(file.getName()).build();
            Intent view = new Intent(Intent.ACTION_VIEW).setDataAndType(uri, item.mime)
                    .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            if (activity.getPackageManager().queryIntentActivities(view,
                    PackageManager.MATCH_DEFAULT_ONLY).isEmpty()) return false;
            FILES.put(uri, item);
            activity.startActivity(Intent.createChooser(view, file.getName()));
            return true;
        } catch (Exception unavailable) {
            if (uri != null) FILES.remove(uri);
            return false;
        }
    }

    @Override public boolean onCreate() {
        return true;
    }

    @Override public String getType(Uri uri) {
        Selection item = FILES.get(uri);
        return item == null ? null : item.mime;
    }

    @Override public Cursor query(Uri uri, String[] projection, String selection,
                                  String[] selectionArgs, String sortOrder) {
        Selection item = FILES.get(uri);
        if (item == null) return null;
        MatrixCursor cursor = new MatrixCursor(projection == null ? COLUMNS : projection, 1);
        MatrixCursor.RowBuilder row = cursor.newRow();
        for (String column : cursor.getColumnNames()) {
            if (OpenableColumns.DISPLAY_NAME.equals(column)) row.add(item.file.getName());
            else if (OpenableColumns.SIZE.equals(column)) row.add(item.stat.st_size);
            else row.add(null);
        }
        return cursor;
    }

    @Override public ParcelFileDescriptor openFile(Uri uri, String mode) throws FileNotFoundException {
        Selection item = FILES.get(uri);
        if (item == null || !"r".equals(mode)) throw new FileNotFoundException();
        try {
            FileDescriptor fd = Os.open(item.file.getPath(), OsConstants.O_RDONLY
                    | OsConstants.O_CLOEXEC | OsConstants.O_NOFOLLOW | OsConstants.O_NONBLOCK, 0);
            try {
                // Do not hand out a replacement file if the selection has since moved.
                StructStat now = Os.fstat(fd);
                if (OsConstants.S_ISREG(now.st_mode) && now.st_dev == item.stat.st_dev
                        && now.st_ino == item.stat.st_ino) return ParcelFileDescriptor.dup(fd);
            } finally {
                Os.close(fd);
            }
        } catch (Exception unavailable) {
            throw new FileNotFoundException();
        }
        throw new FileNotFoundException();
    }

    @Override public Uri insert(Uri uri, ContentValues values) {
        throw new UnsupportedOperationException();
    }

    @Override public int update(Uri uri, ContentValues values, String where, String[] args) {
        throw new UnsupportedOperationException();
    }

    @Override public int delete(Uri uri, String where, String[] args) {
        throw new UnsupportedOperationException();
    }
}
