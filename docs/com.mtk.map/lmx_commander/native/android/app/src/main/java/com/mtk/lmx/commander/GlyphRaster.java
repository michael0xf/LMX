package com.mtk.lmx.commander;

import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Rect;
import android.graphics.Typeface;

import java.nio.charset.StandardCharsets;

/**
 * Draws one UTF-8 cluster with Android's own font fallback, including
 * COLR emoji that stb_truetype cannot rasterize from glyf outlines.
 * The last bitmap is reused so a missing glyph does not allocate on
 * every keystroke after the software canvas has already been clipped.
 */
public final class GlyphRaster {
    private static final Paint PAINT = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
    private static Bitmap bitmap;
    private static int[] pixels;
    private static int cachedWidth, cachedHeight;

    static {
        PAINT.setTypeface(Typeface.MONOSPACE);
    }

    private GlyphRaster() {}

    public static synchronized int[] draw(byte[] utf8, int width, int height, int foreground) {
        if (utf8 == null || utf8.length == 0 || width < 1 || height < 1) {
            return null;
        }
        String text = new String(utf8, StandardCharsets.UTF_8);
        if (text.isEmpty() || !PAINT.hasGlyph(text)) {
            return null;
        }
        if (bitmap == null || cachedWidth != width || cachedHeight != height) {
            if (bitmap != null) {
                bitmap.recycle();
            }
            bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888);
            pixels = new int[width * height];
            cachedWidth = width;
            cachedHeight = height;
        } else {
            bitmap.eraseColor(0);
        }
        Canvas canvas = new Canvas(bitmap);
        PAINT.setColor(foreground);
        float size = height * 0.86f;
        PAINT.setTextSize(size);
        Rect bounds = new Rect();
        PAINT.getTextBounds(text, 0, text.length(), bounds);
        if (bounds.width() > width - 2 || bounds.height() > height - 2) {
            float fit = 1f;
            if (bounds.width() > 0) {
                fit = Math.min(fit, (width - 2f) / bounds.width());
            }
            if (bounds.height() > 0) {
                fit = Math.min(fit, (height - 2f) / bounds.height());
            }
            PAINT.setTextSize(Math.max(1f, size * fit));
            PAINT.getTextBounds(text, 0, text.length(), bounds);
        }
        float x = (width - bounds.width()) / 2f - bounds.left;
        float y = (height - bounds.height()) / 2f - bounds.top;
        canvas.drawText(text, x, y, PAINT);
        bitmap.getPixels(pixels, 0, width, 0, 0, width, height);
        return pixels;
    }
}
