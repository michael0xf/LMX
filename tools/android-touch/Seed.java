package lmx.touch;

import android.app.Activity;
import android.app.Instrumentation;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.os.Bundle;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Locale;

/** The unsigned production APK remains unchanged. Only its test signer can
 * install this instrumentation on the fresh emulator. */
public final class Seed extends Instrumentation {
    // A centre crop keeps the 64px square. A stretched thumbnail shows orange bars.
    private static void preview(File path, int width, int height, int color) throws IOException {
        if (!path.createNewFile()) throw new IOException("Expected a fresh preview");
        Bitmap image = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888);
        try (FileOutputStream output = new FileOutputStream(path)) {
            image.eraseColor(0xffff7919);
            Paint paint = new Paint();
            paint.setColor(color);
            int left = (width - 64) / 2, top = (height - 64) / 2;
            new Canvas(image).drawRect(left, top, left + 64, top + 64, paint);
            if (!image.compress(Bitmap.CompressFormat.PNG, 100, output))
                throw new IOException("Cannot encode preview");
        } finally {
            image.recycle();
        }
    }

    @Override public void onCreate(Bundle args) {
        super.onCreate(args);
        File dir = new File(getTargetContext().getFilesDir(), "data");
        try {
            if (!dir.mkdir() && !dir.isDirectory()) throw new IOException("Missing data directory");
            // The upper pane opens data/app on first launch. Sort before the imported
            // shortcuts and leave the lower pane's scrolling fixture unchanged.
            File apps = new File(dir, "app");
            if (!apps.mkdir() && !apps.isDirectory()) throw new IOException("Missing app directory");
            preview(new File(apps, "!0.png"), 192, 64, 0xff38ed86);
            preview(new File(apps, "!1.png"), 64, 192, 0xfff328af);
            for (int i = 1; i <= 160; i++) {
                File row = new File(dir, String.format(Locale.ROOT, "Test-%03d.txt", i));
                if (!row.createNewFile()) throw new IOException("Expected a fresh test directory");
            }
        } catch (IOException failure) {
            throw new IllegalStateException(failure);
        }
        Bundle result = new Bundle();
        result.putString("rows", "160");
        finish(Activity.RESULT_OK, result);
    }
}
