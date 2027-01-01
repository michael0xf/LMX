package com.mtk.lmx.commander;

import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.LinkOption;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

final class ProgramGraph {
    // r31 was the last public APK before install-time receipts.
    private static final String R31 =
            "08c9189cd41f6ffe3e23de3ef705cca516831ba5e53a04c1836e0d17ec037f94";

    static boolean seed(Path path, long version, long previous, String factory)
            throws IOException {
        if (Files.notExists(path, LinkOption.NOFOLLOW_LINKS)) return true;
        if (version == previous || !Files.isRegularFile(path, LinkOption.NOFOLLOW_LINKS))
            return false;
        // No integrity test on launch. Only distinguish an untouched previous
        // release from the user's working graph on an actual upgrade.
        try (InputStream in = Files.newInputStream(path, LinkOption.NOFOLLOW_LINKS)) {
            return copy(in, null).equals(factory == null ? R31 : factory);
        }
    }

    static String copy(InputStream in, OutputStream out) throws IOException {
        MessageDigest sha;
        try {
            sha = MessageDigest.getInstance("SHA-256");
        } catch (NoSuchAlgorithmException impossible) {
            throw new AssertionError(impossible);
        }
        byte[] buffer = new byte[65536];
        for (int n; (n = in.read(buffer)) != -1;) {
            sha.update(buffer, 0, n);
            if (out != null) out.write(buffer, 0, n);
        }
        StringBuilder hex = new StringBuilder(64);
        for (byte b : sha.digest()) {
            hex.append(Character.forDigit((b & 255) >>> 4, 16));
            hex.append(Character.forDigit(b & 15, 16));
        }
        return hex.toString();
    }
}
