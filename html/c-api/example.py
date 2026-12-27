"""Python 3.11+. Run python example.py /absolute/path/liblmx.so to increment the counter."""

import ctypes as C
import sys
from contextlib import ExitStack
from pathlib import Path

ABI = 1
LONG_MAX = (1 << (8 * C.sizeof(C.c_long) - 1)) - 1


def load(path):
    lib = C.CDLL(str(Path(path).resolve(strict=True)))  # cdecl
    ptr, text = C.c_void_p, C.c_char_p

    def bind(name, result, *args):
        fn = getattr(lib, name)
        fn.restype, fn.argtypes = result, args

    bind("lmx_abi", C.c_ulong)
    bind("lmx_open", ptr, C.c_ulong)
    bind("lmx_close", C.c_int, ptr)
    bind("lmx_error", text, ptr)  # ctypes copies the borrowed diagnostic to bytes.
    bind("lmx_read", ptr, ptr, ptr, C.c_size_t)
    bind("lmx_get", ptr, ptr, text)
    bind("lmx_as_long", C.c_int, ptr, C.POINTER(C.c_long))
    bind("lmx_put_long", C.c_int, ptr, text, C.c_long)
    bind("lmx_write", ptr, ptr)
    bind("lmx_view", C.c_int, ptr, C.POINTER(ptr), C.POINTER(C.c_size_t))
    bind("lmx_release", None, ptr)
    return lib


def main(path):
    lib = load(path)
    if lib.lmx_abi() != ABI:
        raise RuntimeError("Unsupported LMX ABI")
    ctx = lib.lmx_open(ABI)
    if not ctx:
        raise RuntimeError("lmx_open failed")

    def check(status):
        if status:
            message = lib.lmx_error(ctx) or b"LMX operation failed"
            raise RuntimeError(message.decode("utf-8", "replace"))

    def close(_kind, error, _traceback):
        status = lib.lmx_close(ctx)
        if status:
            if error is None:
                raise RuntimeError(f"lmx_close failed ({status})")
            error.add_note(f"lmx_close also failed ({status})")

    with ExitStack() as stack:
        stack.push(close)  # Release all values in reverse order before closing.

        def own(value):
            check(not value)
            stack.callback(lib.lmx_release, value)
            return value

        source = b"count: 0\n"
        doc = own(lib.lmx_read(ctx, source, len(source)))
        field = own(lib.lmx_get(doc, b"count"))
        count = C.c_long()
        check(lib.lmx_as_long(field, C.byref(count)))
        if count.value == LONG_MAX:
            raise OverflowError("count + 1 exceeds C long")
        check(lib.lmx_put_long(doc, b"count", count.value + 1))

        output = own(lib.lmx_write(doc))
        data, size = C.c_void_p(), C.c_size_t()
        check(lib.lmx_view(output, C.byref(data), C.byref(size)))
        # Copy the exact byte span while output still owns it.
        sys.stdout.buffer.write(C.string_at(data, size.value) if size.value else b"")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python example.py /absolute/path/liblmx.so")
    main(sys.argv[1])
