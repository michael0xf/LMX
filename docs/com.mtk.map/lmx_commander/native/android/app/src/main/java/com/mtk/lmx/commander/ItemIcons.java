package com.mtk.lmx.commander;

import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.content.res.AssetFileDescriptor;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.ImageDecoder;
import android.graphics.Paint;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.media.MediaMetadataRetriever;
import android.os.ParcelFileDescriptor;
import android.system.Os;
import android.system.OsConstants;
import android.system.StructStat;
import android.webkit.MimeTypeMap;

import java.io.File;
import java.io.FileDescriptor;
import java.nio.ByteBuffer;
import java.nio.charset.StandardCharsets;
import java.util.Locale;

/** Called by the native item worker. A null result keeps the row's original symbol. */
final class ItemIcons {
    private ItemIcons() {}

    static int[] load(Context context, byte[] key, int kind, int side) {
        if (context == null || key == null || key.length == 0 || key.length > 8192
                || side < 1 || side > 512 || (kind != 0 && kind != 1)) return null;
        try {
            String value = StandardCharsets.UTF_8.newDecoder().decode(ByteBuffer.wrap(key)).toString();
            if (value.indexOf('\0') >= 0) return null;
            if (kind == 0) return app(context.getPackageManager(), value, side);
            File file = new File(value);
            if (!file.isAbsolute()) return null;
            String name = file.getName();
            int dot = name.lastIndexOf('.');
            if (dot < 0 || dot == name.length() - 1) return null;
            String ext = name.substring(dot + 1).toLowerCase(Locale.ROOT);
            if (ext.equals("txt") || ext.equals("var") || ext.equals("zip") || ext.equals("mp3"))
                return null;
            String mime = MimeTypeMap.getSingleton().getMimeTypeFromExtension(ext);
            if (mime != null && mime.startsWith("audio/")) return null;
            PackageManager pm = context.getPackageManager();
            if (ext.equals("shell")) return app(pm, context.getPackageName(), side);
            boolean link = ext.equals("link");
            boolean image = mime != null && mime.startsWith("image/");
            boolean video = mime != null && mime.startsWith("video/");
            if (!link && !image && !video) {
                if (mime == null) return null;
                Intent view = new Intent(Intent.ACTION_VIEW).setType(mime);
                for (ResolveInfo info : pm.queryIntentActivities(view, PackageManager.MATCH_DEFAULT_ONLY)) {
                    if (info.activityInfo != null && info.activityInfo.packageName != null)
                        return app(pm, info.activityInfo.packageName, side);
                }
                return null;
            }

            // Only open regular files. Keep the same descriptor through decoding even
            // if the panel changes or the file is replaced while the job is pending.
            String path = file.getCanonicalPath();
            if (path.startsWith("/dev/") || path.startsWith("/proc/") || path.startsWith("/sys/")
                    || !OsConstants.S_ISREG(Os.lstat(value).st_mode)) return null;
            FileDescriptor fd = Os.open(value, OsConstants.O_RDONLY | OsConstants.O_NOFOLLOW
                    | OsConstants.O_NONBLOCK | OsConstants.O_CLOEXEC, 0);
            try {
                StructStat stat = Os.fstat(fd);
                if (!OsConstants.S_ISREG(stat.st_mode) || stat.st_size <= 0) return null;
                if (link) return app(pm, linkPackage(fd, stat.st_size), side);
                Bitmap source = image ? image(fd, side) : video(fd, side);
                if (source == null) return null;
                try {
                    return pixels(source, null, side);
                } finally {
                    source.recycle();
                }
            } finally {
                Os.close(fd);
            }
        } catch (Exception | OutOfMemoryError unavailable) {
            // The medium, package or permission can disappear between listing and decoding.
            return null;
        }
    }

    private static String linkPackage(FileDescriptor fd, long size) throws Exception {
        if (size >= 16416) return null; // Same limit as port_links.h.
        byte[] bytes = new byte[(int) size];
        for (int used = 0; used < bytes.length;) {
            int n = Os.read(fd, bytes, used, bytes.length - used);
            if (n <= 0) return null;
            used += n;
        }
        String body = new String(bytes, StandardCharsets.UTF_8);
        if (body.startsWith("packageName=")) {
            return body.substring("packageName=".length()).split("[\\r\\n]", 2)[0];
        }
        // LMX writes Android packages as desktop entries. Its "application"
        // identifiers name built-in commands handled by the native renderer.
        if (!body.startsWith("desktop:")) return null;
        String id = body.substring("desktop:".length()).trim();
        return id.length() > 2 && id.startsWith("\"") && id.endsWith("\"")
                ? id.substring(1, id.length() - 1) : null;
    }

    private static int[] app(PackageManager pm, String pack, int side)
            throws PackageManager.NameNotFoundException {
        if (pack == null || !pack.matches("[A-Za-z0-9_.]+")) return null;
        Intent launch = pm.getLaunchIntentForPackage(pack);
        Drawable icon = launch == null ? pm.getApplicationIcon(pack) : pm.getActivityIcon(launch);
        return icon == null ? null : pixels(null, icon, side);
    }

    private static Bitmap image(FileDescriptor fd, int side) throws Exception {
        ImageDecoder.Source source = ImageDecoder.createSource(() -> new AssetFileDescriptor(
                ParcelFileDescriptor.dup(fd), 0, AssetFileDescriptor.UNKNOWN_LENGTH));
        return ImageDecoder.decodeBitmap(source, (decoder, info, ignored) -> {
            // ImageDecoder applies EXIF rotation and mirroring. Bound both dimensions
            // before allocating a software bitmap, including for panoramic photos.
            int w = info.getSize().getWidth(), h = info.getSize().getHeight();
            double scale = Math.min(1.0, Math.min((double) side / Math.min(w, h),
                    4.0 * side / Math.max(w, h)));
            decoder.setAllocator(ImageDecoder.ALLOCATOR_SOFTWARE);
            decoder.setTargetSize(Math.max(1, (int) Math.round(w * scale)),
                    Math.max(1, (int) Math.round(h * scale)));
        });
    }

    private static Bitmap video(FileDescriptor fd, int side) throws Exception {
        try (MediaMetadataRetriever retriever = new MediaMetadataRetriever()) {
            retriever.setDataSource(fd);
            // A representative frame, scaled in the decoder before the square crop.
            return retriever.getScaledFrameAtTime(-1, MediaMetadataRetriever.OPTION_CLOSEST_SYNC,
                    2 * side, 2 * side);
        }
    }

    private static int[] pixels(Bitmap source, Drawable icon, int side) {
        Bitmap result = Bitmap.createBitmap(side, side, Bitmap.Config.ARGB_8888);
        try {
            Canvas canvas = new Canvas(result);
            if (source != null) {
                int w = source.getWidth(), h = source.getHeight(), edge = Math.min(w, h);
                int x = (w - edge) / 2, y = (h - edge) / 2;
                canvas.drawBitmap(source, new Rect(x, y, x + edge, y + edge),
                        new Rect(0, 0, side, side), new Paint(Paint.FILTER_BITMAP_FLAG));
            } else {
                icon.setBounds(0, 0, side, side);
                icon.draw(canvas);
            }
            int[] argb = new int[side * side];
            result.getPixels(argb, 0, side, 0, 0, side, side);
            return argb;
        } finally {
            result.recycle();
        }
    }
}
