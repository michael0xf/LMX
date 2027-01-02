package lmx;

import com.sun.jna.Library;
import com.sun.jna.Native;
import com.sun.jna.NativeLong;
import com.sun.jna.Pointer;
import com.sun.jna.ptr.DoubleByReference;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.NativeLongByReference;
import com.sun.jna.ptr.PointerByReference;
import java.io.Closeable;
import java.io.File;
import java.nio.ByteBuffer;
import java.nio.charset.CharacterCodingException;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;
import java.util.function.Supplier;
import lmx.Abi.Length;
import lmx.Abi.Size;

/** One serial, reusable actor context. Closing it releases all outstanding values. */
public final class Lmx implements Closeable {
    public enum Kind {
        NULL, BOOL, INTEGER, REAL, TEXT, BYTES, STRUCT, ARRAY, LINK, METHOD, RESOURCE, OTHER
    }

    public enum Status {
        OK, NOT_FOUND, TYPE, RANGE, PARSE, AMBIGUOUS, STALE, BUSY, LIMIT, MEMORY,
        CONTEXT, DENIED, UNAVAILABLE, FORMAT, IO, FOREIGN, CANCELLED, UNKNOWN_OUTCOME,
        ARGUMENT, CONFLICT
    }

    public static final class Failure extends RuntimeException {
        private static final long serialVersionUID = 1L;
        public final Status status;
        Failure(int code, String message) {
            super(message);
            status = Status.values()[code];
        }
    }

    private final Abi api;
    private final Set<Value> owned = new HashSet<>();
    private Pointer context;

    public Lmx() { this(System.getenv("LMX_LIBRARY")); }

    public Lmx(String file) {
        if (file == null || !new File(file).isAbsolute())
            throw new IllegalArgumentException("Set LMX_LIBRARY to the absolute path of the Embedded library");
        api = Native.load(file, Abi.class,
                Collections.singletonMap(Library.OPTION_STRING_ENCODING, "UTF-8"));
        if (abi() != 1) throw new IllegalStateException("LMX ABI 1 required");
        context = api.lmx_open(new NativeLong(1));
        if (context == null) throw new IllegalStateException("Cannot open LMX context");
    }

    private static byte[] utf8(String text) {
        if (!StandardCharsets.UTF_8.newEncoder().canEncode(text))
            throw new IllegalArgumentException("Invalid UTF-16");
        return text.getBytes(StandardCharsets.UTF_8);
    }

    private static String cstring(String text) {
        if (text != null && (text.indexOf('\0') >= 0 || !StandardCharsets.UTF_8.newEncoder().canEncode(text)))
            throw new IllegalArgumentException("Invalid C string");
        return text;
    }

    private static NativeLong number(long n) {
        return new NativeLong(NativeLong.SIZE == 4 ? Math.toIntExact(n) : n);
    }

    private Pointer ctx() {
        if (context == null) throw new IllegalStateException("Closed context");
        return context;
    }

    private Pointer handle(Value value) {
        if (value == null) return null;
        if (value.owner() != this) throw new IllegalArgumentException("Foreign context");
        if (value.pointer == null) throw new IllegalStateException("Released LMX value");
        return value.pointer;
    }

    private void check(int code) {
        if (code != 0) throw new Failure(code, api.lmx_error(ctx()));
    }

    private Value take(Pointer pointer) {
        if (pointer == null) {
            check(api.lmx_status(ctx()));
            throw new IllegalStateException("LMX returned no value");
        }
        try {
            Value result = new Value(pointer);
            owned.add(result);
            return result;
        } catch (Throwable error) {
            api.lmx_release(pointer);
            throw error;
        }
    }

    public long abi() { return api.lmx_abi().longValue(); }
    public synchronized Status status() { return Status.values()[api.lmx_status(ctx())]; }
    public synchronized String error() { return api.lmx_error(ctx()); }
    public synchronized Value diagnostic() { return take(api.lmx_diagnostic(ctx())); }

    public Value read(String source) { return read(utf8(source)); }
    public synchronized Value read(byte[] source) {
        return take(api.lmx_read(ctx(), source, new Size(source.length)));
    }

    /** Forward the complete LMX envelope unchanged, including an optional limit. */
    public Value message(String request) { return message(utf8(request)); }
    public synchronized Value message(byte[] request) {
        return take(api.lmx_message(ctx(), request, new Size(request.length)));
    }
    public synchronized String messageText(String request) {
        try (Value reply = message(request)) { return reply.dumps(); }
    }

    public synchronized Value create(Kind kind) { return take(api.lmx_new(ctx(), kind.ordinal() + 1)); }
    public synchronized Value integer(long x) { return take(api.lmx_long(ctx(), number(x))); }
    public synchronized Value real(double x) { return take(api.lmx_double(ctx(), x)); }
    public synchronized Value bool(boolean x) { return take(api.lmx_bool(ctx(), x ? 1 : 0)); }
    public synchronized Value text(String x) {
        byte[] bytes = utf8(x);
        return take(api.lmx_text(ctx(), bytes, new Size(bytes.length)));
    }
    public synchronized Value bytes(byte[] data) {
        return take(api.lmx_bytes(ctx(), data, new Size(data.length)));
    }
    public synchronized Value operate(String operation, Value input, Value options) {
        return take(api.lmx_do(ctx(), cstring(operation), handle(input), handle(options)));
    }

    public int loaderCheck() {
        synchronized (Abi.class) { return api.lmx_loader_check(); }
    }
    public int loaderList(byte[] buffer, long[] required, String folder, boolean online, boolean consent) {
        if (required.length == 0) throw new IllegalArgumentException("Missing size output");
        synchronized (Abi.class) {
            Length size = new Length();
            int status = api.lmx_loader_list(cstring(folder), online ? 1 : 0, consent ? 1 : 0,
                    buffer, new Size(buffer == null ? 0 : buffer.length), size);
            required[0] = size.value();
            return status;
        }
    }
    public int loaderInstall(String selection, long[] completed, String folder, boolean online, boolean consent) {
        if (completed.length == 0) throw new IllegalArgumentException("Missing count output");
        synchronized (Abi.class) {
            Length count = new Length();
            int status = api.lmx_loader_install(cstring(Objects.requireNonNull(selection)),
                    cstring(folder), online ? 1 : 0, consent ? 1 : 0, count);
            completed[0] = count.value();
            return status;
        }
    }
    public int loaderApply(String action, String name, String version, String folder,
                           boolean online, boolean consent) {
        synchronized (Abi.class) {
            return api.lmx_loader_apply(cstring(Objects.requireNonNull(action)), cstring(name),
                    cstring(version), cstring(folder), online ? 1 : 0, consent ? 1 : 0);
        }
    }

    @Override public synchronized void close() {
        if (context == null) return;
        for (Value v : owned.toArray(new Value[0])) v.close();
        check(api.lmx_close(context));
        context = null;
    }

    /** A lookup owns its result independently of its parent document. */
    public final class Value implements Closeable {
        private Pointer pointer;
        private Value(Pointer pointer) { this.pointer = pointer; }
        private Lmx owner() { return Lmx.this; }
        private Pointer ptr() { return handle(this); }
        private <T> T locked(Supplier<T> body) {
            synchronized (Lmx.this) { return body.get(); }
        }

        public Kind kind() {
            return locked(() -> {
                IntByReference result = new IntByReference();
                check(api.lmx_kind(ptr(), result));
                return Kind.values()[result.getValue() - 1];
            });
        }
        public long count() {
            return locked(() -> {
                Length n = new Length();
                check(api.lmx_count(ptr(), n));
                return n.value();
            });
        }
        public Value at(long index) { return locked(() -> take(api.lmx_at(ptr(), new Size(index)))); }
        public Value key(long index) { return locked(() -> take(api.lmx_key(ptr(), new Size(index)))); }
        public Value get(String key) {
            return locked(() -> take(api.lmx_get(ptr(), cstring(Objects.requireNonNull(key)))));
        }
        public Value nth(String key, long occurrence) {
            byte[] bytes = utf8(key);
            return locked(() -> take(api.lmx_nth(ptr(), bytes, new Size(bytes.length), new Size(occurrence))));
        }
        public long asLong() {
            return locked(() -> {
                NativeLongByReference result = new NativeLongByReference();
                check(api.lmx_as_long(ptr(), result));
                return result.getValue().longValue();
            });
        }
        public double asDouble() {
            return locked(() -> {
                DoubleByReference result = new DoubleByReference();
                check(api.lmx_as_double(ptr(), result));
                return result.getValue();
            });
        }
        public byte[] view() {
            return locked(() -> {
                PointerByReference p = new PointerByReference();
                Length size = new Length();
                check(api.lmx_view(ptr(), p, size));
                int n = Math.toIntExact(size.value());
                return n == 0 ? new byte[0] : p.getValue().getByteArray(0, n);
            });
        }
        public String asText() {
            try {
                return StandardCharsets.UTF_8.newDecoder().decode(ByteBuffer.wrap(view())).toString();
            } catch (CharacterCodingException e) {
                throw new IllegalArgumentException("Invalid UTF-8", e);
            }
        }
        public Value write() { return locked(() -> take(api.lmx_write(ptr()))); }
        public String dumps() {
            try (Value result = write()) { return result.asText(); }
        }
        public void putLong(String key, long n) {
            synchronized (Lmx.this) { check(api.lmx_put_long(ptr(), cstring(key), number(n))); }
        }
        public void put(String key, Value value) {
            synchronized (Lmx.this) { check(api.lmx_put(ptr(), cstring(key), handle(Objects.requireNonNull(value)))); }
        }
        public void append(String key, Value value) {
            synchronized (Lmx.this) { check(api.lmx_append(ptr(), cstring(key), handle(Objects.requireNonNull(value)))); }
        }
        public void erase(long index) {
            synchronized (Lmx.this) { check(api.lmx_erase(ptr(), new Size(index))); }
        }
        public Value bind(String name) { return locked(() -> take(api.lmx_bind(ptr(), cstring(name)))); }
        public Value invoke(Value[] args, Value named) {
            return locked(() -> {
                Pointer[] argv = args.length == 0 ? null : new Pointer[args.length];
                for (int i = 0; i < args.length; ++i) argv[i] = handle(Objects.requireNonNull(args[i]));
                return take(api.lmx_invoke(ptr(), new Size(args.length), argv, handle(named)));
            });
        }
        @Override public void close() {
            synchronized (Lmx.this) {
                if (pointer == null) return;
                api.lmx_release(pointer);
                pointer = null;
                owned.remove(this);
            }
        }
    }
}
