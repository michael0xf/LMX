package lmx.touch;

import android.app.Activity;
import android.app.Instrumentation;
import android.os.Bundle;
import java.io.File;
import java.io.IOException;
import java.util.Locale;

/** The unsigned production APK remains unchanged. Only its test signer can
 * install this instrumentation on the fresh emulator. */
public final class Seed extends Instrumentation {
    @Override public void onCreate(Bundle args) {
        super.onCreate(args);
        File dir = new File(getTargetContext().getFilesDir(), "data");
        try {
            if (!dir.mkdir() && !dir.isDirectory()) throw new IOException("Missing data directory");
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
