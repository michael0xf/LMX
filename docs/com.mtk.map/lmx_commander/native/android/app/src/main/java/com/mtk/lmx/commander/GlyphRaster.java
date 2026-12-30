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
 */
public final class GlyphRaster {
    private GlyphRaster() {}

    public static int[] draw(byte[] utf8, int width, int height, int foreground) {
        if (utf8 == null || utf8.length == 0 || width < 1 || height < 1) {
            return null;
        }
        String text = new String(utf8, StandardCharsets.UTF_8);
        if (text.isEmpty()) {
            return null;
        }
        Bitmap bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888);
        Canvas canvas = new Canvas(bitmap);
        Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        paint.setTypeface(Typeface.DEFAULT);
        paint.setColor(foreground);
        float size = height * 0.86f;
        paint.setTextSize(size);
        Rect bounds = new Rect();
        paint.getTextBounds(text, 0, text.length(), bounds);
        if (bounds.width() > width - 2 || bounds.height() > height - 2) {
            float fit = 1f;
            if (bounds.width() > 0) {
                fit = Math.min(fit, (width - 2f) / bounds.width());
            }
            if (bounds.height() > 0) {
                fit = Math.min(fit, (height - 2f) / bounds.height());
            }
            paint.setTextSize(Math.max(1f, size * fit));
            paint.getTextBounds(text, 0, text.length(), bounds);
        }
        float x = (width - bounds.width()) / 2f - bounds.left;
        float y = (height - bounds.height()) / 2f - bounds.top;
        canvas.drawText(text, x, y, paint);
        int[] pixels = new int[width * height];
        bitmap.getPixels(pixels, 0, width, 0, 0, width, height);
        bitmap.recycle();
        return pixels;
    }
}
