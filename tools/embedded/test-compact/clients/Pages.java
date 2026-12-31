import lmx.Lmx;

public final class Pages {
    public static void main(String[] args) {
        try (Lmx c = new Lmx(); Lmx.Value doc = c.read("pages: 41\n")) {
            try (Lmx.Value n = doc.get("pages")) {
                doc.putLong("pages", n.asLong() + 1);
            }
            String out = doc.dumps();
            if (!out.equals("pages: 42")) throw new AssertionError(out);
            try {
                c.messageText("message:\n    id: \"java\"\n    expression:\n"
                        + "        invoke:\n            method: \"tools/list\"\n");
                throw new AssertionError("Compact unexpectedly answered tools/list");
            } catch (Lmx.Failure e) {
                if (e.status != Lmx.Status.UNAVAILABLE) throw e;
            }
            System.out.println(out);
        }
    }
}
