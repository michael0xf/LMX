"""The C ABI in html/c-api/lmx.h. Load only a caller-selected or bundled file."""

import ctypes as C
import platform
import sys
from enum import IntEnum
from pathlib import Path

ABI = 1
LONG_MAX = (1 << (8 * C.sizeof(C.c_long) - 1)) - 1
LONG_MIN = -LONG_MAX - 1
SIZE_MAX = C.c_size_t(-1).value


class Status(IntEnum):
    OK = 0
    NOT_FOUND = 1
    TYPE = 2
    RANGE = 3
    PARSE = 4
    AMBIGUOUS = 5
    STALE = 6
    BUSY = 7
    LIMIT = 8
    MEMORY = 9
    CONTEXT = 10
    DENIED = 11
    UNAVAILABLE = 12
    FORMAT = 13
    IO = 14
    FOREIGN = 15
    CANCELLED = 16
    UNKNOWN_OUTCOME = 17
    ARGUMENT = 18
    CONFLICT = 19


class Kind(IntEnum):
    NULL = 1
    BOOL = 2
    INTEGER = 3
    REAL = 4
    TEXT = 5
    BYTES = 6
    STRUCT = 7
    ARRAY = 8
    LINK = 9
    METHOD = 10
    RESOURCE = 11
    OTHER = 12


class ArchitectureError(OSError):
    """The binary targets a different CPU or data model."""


class ABIError(ImportError):
    """The binary does not implement ABI 1."""


# Distinct pointer types keep ctypes from unwrapping addresses to Python ints.
class Ctx(C.c_void_p):
    pass


class Val(C.c_void_p):
    pass


_P, _S, _N, _I = C.c_void_p, C.c_char_p, C.c_size_t, C.c_int
_SIGNATURES = {
    "lmx_abi": (C.c_ulong,),
    "lmx_open": (Ctx, C.c_ulong),
    "lmx_close": (_I, Ctx),
    "lmx_status": (_I, Ctx),
    "lmx_error": (_S, Ctx),
    "lmx_diagnostic": (Val, Ctx),
    "lmx_release": (None, Val),
    "lmx_read": (Val, Ctx, _P, _N),
    "lmx_write": (Val, Val),
    "lmx_kind": (_I, Val, C.POINTER(_I)),
    "lmx_count": (_I, Val, C.POINTER(_N)),
    "lmx_at": (Val, Val, _N),
    "lmx_key": (Val, Val, _N),
    "lmx_get": (Val, Val, _S),
    "lmx_nth": (Val, Val, _S, _N, _N),
    "lmx_as_long": (_I, Val, C.POINTER(C.c_long)),
    "lmx_as_double": (_I, Val, C.POINTER(C.c_double)),
    "lmx_view": (_I, Val, C.POINTER(_P), C.POINTER(_N)),
    "lmx_new": (Val, Ctx, _I),
    "lmx_long": (Val, Ctx, C.c_long),
    "lmx_double": (Val, Ctx, C.c_double),
    "lmx_bool": (Val, Ctx, _I),
    "lmx_text": (Val, Ctx, _S, _N),
    "lmx_bytes": (Val, Ctx, _P, _N),
    "lmx_put_long": (_I, Val, _S, C.c_long),
    "lmx_put": (_I, Val, _S, Val),
    "lmx_append": (_I, Val, _S, Val),
    "lmx_erase": (_I, Val, _N),
    "lmx_do": (Val, Ctx, _S, Val, Val),
    "lmx_bind": (Val, Val, _S),
    "lmx_invoke": (Val, Val, _N, C.POINTER(Val), Val),
}


def _wrong_architecture(path, exc):
    if getattr(exc, "winerror", None) == 193 or "architecture" in str(exc).lower():
        return True
    # Linux may report ENOENT for a present ELF file with a foreign e_machine.
    with path.open("rb") as stream:
        header = stream.read(20)
    if len(header) < 20 or not header.startswith(b"\x7fELF"):
        return False
    if header[4] != C.sizeof(C.c_void_p) // 4 or header[5] != (1 if sys.byteorder == "little" else 2):
        return True
    machine = platform.machine().lower()
    if C.sizeof(C.c_void_p) == 4:
        machine = {"x86_64": "i686", "aarch64": "armv7l"}.get(machine, machine)
    expected = {"x86_64": 62, "amd64": 62, "i686": 3, "i386": 3,
                "arm64": 183, "aarch64": 183, "armv7l": 40, "riscv64": 243}
    return machine in expected and int.from_bytes(header[18:20], sys.byteorder) != expected[machine]


def _load(path):
    try:
        lib = C.CDLL(str(path))
    except OSError as exc:
        if _wrong_architecture(path, exc):
            raise ArchitectureError(f"{path} is incompatible with {platform.machine()} Python") from exc
        raise
    for name, (result, *args) in _SIGNATURES.items():
        try:
            fn = getattr(lib, name)
        except AttributeError as exc:
            raise ABIError(f"{path} does not export {name}") from exc
        fn.restype, fn.argtypes = result, args
        if name == "lmx_abi":
            version = fn()
            if version != ABI:
                raise ABIError(f"{path} implements LMX ABI {version}, expected {ABI}")
    # The first ABI 1 release predates the message entry point.
    message = getattr(lib, "lmx_message", None)
    if message is not None:
        message.restype, message.argtypes = Val, [Ctx, _P, _N]
    # ABI 1 libraries can also be built without the compact loader.
    for name, args in (("lmx_loader_check", []),
                       ("lmx_loader_apply", [_S, _S, _S, _S, _I, _I]),
                       ("lmx_loader_list", [_S, _I, _I, _P, _N, C.POINTER(_N)]),
                       ("lmx_loader_install", [_S, _S, _I, _I, C.POINTER(_N)])):
        fn = getattr(lib, name, None)
        if fn is not None:
            fn.restype, fn.argtypes = _I, args
    return lib


_libraries = {}


def load(path=None):
    if path is None:
        name = {"win32": "lmx.dll", "darwin": "liblmx.dylib"}.get(sys.platform, "liblmx.so")
        path = Path(__file__).resolve().parent.parent / name
    path = Path(path)
    if not path.is_absolute():
        raise ValueError("LMX library path must be absolute")
    path = path.resolve(strict=True)
    lib = _libraries.get(path)
    if lib is None:
        # Only publish a fully configured CDLL. Two concurrent first loads
        # may prepare wrappers independently for the same shared object.
        lib = _libraries.setdefault(path, _load(path))
    return lib
