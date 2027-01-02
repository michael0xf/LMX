package lmx;

import com.sun.jna.IntegerType;
import com.sun.jna.Library;
import com.sun.jna.Native;
import com.sun.jna.NativeLong;
import com.sun.jna.Pointer;
import com.sun.jna.ptr.ByReference;
import com.sun.jna.ptr.DoubleByReference;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.NativeLongByReference;
import com.sun.jna.ptr.PointerByReference;

/** Private cdecl boundary. A C long differs from a size_t on Win64. */
interface Abi extends Library {
    final class Size extends IntegerType {
        private static final long serialVersionUID = 1L;
        public Size() { this(0); }
        Size(long n) {
            super(Native.SIZE_T_SIZE, n, true);
            if (n < 0) throw new IllegalArgumentException("Negative size or index");
        }
    }

    final class Length extends ByReference {
        public Length() { super(Native.SIZE_T_SIZE); }
        long value() {
            return Native.SIZE_T_SIZE == 4
                ? Integer.toUnsignedLong(getPointer().getInt(0)) : getPointer().getLong(0);
        }
    }

    NativeLong lmx_abi();
    Pointer lmx_open(NativeLong abi);
    int lmx_close(Pointer context);
    int lmx_status(Pointer context);
    String lmx_error(Pointer context);
    Pointer lmx_diagnostic(Pointer context);
    void lmx_release(Pointer value);
    Pointer lmx_message(Pointer context, byte[] input, Size length);
    Pointer lmx_read(Pointer context, byte[] input, Size length);
    Pointer lmx_write(Pointer value);
    int lmx_kind(Pointer value, IntByReference kind);
    int lmx_count(Pointer value, Length count);
    Pointer lmx_at(Pointer value, Size index);
    Pointer lmx_key(Pointer value, Size index);
    Pointer lmx_get(Pointer value, String key);
    Pointer lmx_nth(Pointer value, byte[] key, Size bytes, Size occurrence);
    int lmx_as_long(Pointer value, NativeLongByReference result);
    int lmx_as_double(Pointer value, DoubleByReference result);
    int lmx_view(Pointer value, PointerByReference bytes, Length length);
    Pointer lmx_new(Pointer context, int kind);
    Pointer lmx_long(Pointer context, NativeLong n);
    Pointer lmx_double(Pointer context, double n);
    Pointer lmx_bool(Pointer context, int yes);
    Pointer lmx_text(Pointer context, byte[] text, Size length);
    Pointer lmx_bytes(Pointer context, byte[] bytes, Size length);
    int lmx_put_long(Pointer value, String key, NativeLong n);
    int lmx_put(Pointer value, String key, Pointer child);
    int lmx_append(Pointer value, String key, Pointer child);
    int lmx_erase(Pointer value, Size index);
    Pointer lmx_do(Pointer context, String operation, Pointer input, Pointer options);
    Pointer lmx_bind(Pointer owner, String name);
    Pointer lmx_invoke(Pointer method, Size count, Pointer[] arguments, Pointer named);
    int lmx_loader_check();
    int lmx_loader_list(String folder, int online, int consent, byte[] buffer, Size capacity, Length required);
    int lmx_loader_install(String selection, String folder, int online, int consent, Length completed);
    int lmx_loader_apply(String action, String name, String version, String folder, int online, int consent);
}
