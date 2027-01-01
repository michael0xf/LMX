package com.mtk.lmx.compact;

import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

/** Copy a single intact download. The native loader wrote the receipt only
 * after verifying the signed catalogue, exact byte count and file hash. */
final class ModuleDownload {
    interface Destination {
        OutputStream open() throws IOException;
    }

    private static final String WORD = "[A-Za-z0-9][A-Za-z0-9_.+-]{0,95}";

    static File find(File files, String id, String version) throws IOException {
        if (!id.matches(WORD + "(?:@" + WORD + ")?") || !version.matches(WORD))
            throw new IOException("Choose a name and version from install list.");
        String[] parts = id.split("@");
        File root = new File(files.getCanonicalFile(), "data/modules");
        if (parts.length == 2 && !parts[1].equals("any"))
            root = new File(root, ".target-" + parts[1]);
        File dir = new File(root, parts[0] + "@" + version);
        if (!dir.equals(dir.getCanonicalFile()))
            throw new IOException("Invalid module directory.");
        File[] entries = dir.listFiles(f -> !f.getName().equals(".lmx-installed"));
        if (entries == null || entries.length != 1 || !entries[0].isFile()
                || !entries[0].equals(entries[0].getCanonicalFile())
                || !entries[0].getName().matches("LMX-[A-Za-z0-9_.+-]+\\.(zip|apk|tar\\.gz)"))
            throw new IOException("Install an intact package first (APK, Compact, Embedded, Preview or libraries).");
        return entries[0];
    }

    static void save(File file, Destination destination) throws IOException {
        File receipt = new File(file.getParentFile(), ".lmx-installed");
        if (!receipt.equals(receipt.getCanonicalFile()) || receipt.length() != 64)
            throw new IOException("Missing installation receipt.");
        String expected = new String(Files.readAllBytes(receipt.toPath()), StandardCharsets.US_ASCII);
        MessageDigest hash;
        try {
            hash = MessageDigest.getInstance("SHA-256");
        } catch (NoSuchAlgorithmException e) {
            throw new IOException(e);
        }
        try (FileInputStream in = new FileInputStream(file)) {
            byte[] buffer = new byte[65536];
            int n;
            while ((n = in.read(buffer)) != -1) hash.update(buffer, 0, n);
            StringBuilder actual = new StringBuilder(64);
            for (byte b : hash.digest())
                actual.append(Character.forDigit((b & 255) >>> 4, 16)).append(Character.forDigit(b & 15, 16));
            if (!expected.contentEquals(actual)) throw new IOException("The installed file changed.");
            in.getChannel().position(0);
            try (OutputStream out = destination.open()) {
                if (out == null) throw new IOException("Cannot open the selected destination.");
                while ((n = in.read(buffer)) != -1) out.write(buffer, 0, n);
            }
        }
    }
}
