import java.util.Arrays;
import lmx.Lmx;
import lmx.Lmx.Value;
import lmx.Lmx.Kind;

public final class Example {
    private static void verify(boolean ok) {
        if (!ok) throw new AssertionError("Unexpected LMX result");
    }

    private static void checkModule(Lmx c, String path) {
        try (Value file = c.text(path); Value consent = c.bool(true);
             Value options = c.create(Kind.STRUCT)) {
            options.put("consent", consent);
            try (Value owner = c.operate("module.attach", file, options)) {
                try (Value method = owner.bind("test.answer");
                     Value n = method.invoke(new Value[0], null)) {
                    verify(n.asLong() == 42);
                }
                try (Value detached = c.operate("module.detach", owner, null)) {
                    verify(detached.kind() == Kind.NULL);
                }
            }
        }
    }

    public static void main(String[] args) {
        Value retained;
        try (Lmx c = new Lmx(); Value doc = c.read("count: 0\n")) {
            verify(c.abi() == 1);
            try (Value count = doc.get("count")) {
                doc.putLong("count", count.asLong() + 1);
                try {
                    count.asLong();
                    throw new AssertionError("Stale value accepted");
                } catch (Lmx.Failure e) {
                    verify(e.status == Lmx.Status.STALE);
                }
            }
            String output = doc.dumps();
            verify(output.trim().equals("count: 1"));
            try (Value decoded = c.read(output); Value first = decoded.at(0);
                 Value key = decoded.key(0)) {
                verify(first.asLong() == 1 && key.asText().equals("count"));
            }

            // The first argument, when present, is the optional actor limit in ms.
            String limit = args.length == 0 ? "" : "    limit: " + Long.parseLong(args[0]) + "\n";
            String request = "message:\n    id: \"list-1\"\n" + limit
                    + "    expression:\n        invoke:\n            method: \"tools/list\"\n";
            try (Value answer = c.message(request); Value message = answer.get("message");
                 Value id = message.get("correlation")) {
                verify(id.asText().equals("list-1"));
            }
            String response = c.messageText(request);
            verify(response.contains("list-1") && response.contains("catalogue"));

            byte[] data = { 0, 1, 0, -1 };
            try (Value text = c.text("Мир ☀"); Value bytes = c.bytes(data);
                 Value number = c.real(1.5); Value integer = c.integer(-3);
                 Value items = c.create(Kind.ARRAY)) {
                verify(Arrays.equals(data, bytes.view()) && number.asDouble() == 1.5);
                items.append(null, integer);
                try (Value item = items.at(0)) { verify(item.asLong() == -3); }
                try (Lmx other = new Lmx(); Value foreign = other.text("xxx")) {
                    try {
                        doc.put("foreign", foreign);
                        throw new AssertionError("Foreign value accepted");
                    } catch (IllegalArgumentException expected) { }
                }
                doc.put("name", text);
                doc.append("name", integer);
                try (Value second = doc.nth("name", 1)) {
                    verify(second.asLong() == -3);
                }
                doc.erase(2);
                try (Value name = doc.get("name")) {
                    verify(doc.count() == 2 && name.asText().equals("Мир ☀"));
                }
            }
            try {
                doc.get("missing");
                throw new AssertionError("Missing key accepted");
            } catch (Lmx.Failure e) {
                verify(e.status == Lmx.Status.NOT_FOUND && c.status() == e.status && !c.error().isEmpty());
                try (Value diagnostic = c.diagnostic(); Value code = diagnostic.get("code")) {
                    verify(code.asLong() == e.status.ordinal());
                }
            }
            if (args.length > 1) checkModule(c, args[1]);
            retained = doc.get("count");
        }
        retained.close(); // already released at context close
        try {
            retained.asLong();
            throw new AssertionError("Released handle accepted");
        } catch (IllegalStateException expected) {
            System.out.println("PASS Java document, message and ownership");
        }
    }
}
