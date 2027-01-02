"""Owned objects for LMX ABI 1. All graph and operation semantics live in LMX."""

import ctypes as C
from contextlib import ExitStack

from . import _abi
from ._abi import Kind, Status


class LMXError(Exception):
    def __init__(self, code, message, diagnostic=None):
        super().__init__(message)
        self.code = code
        self.diagnostic = diagnostic or {"code": code, "message": message}
        self.path = self.diagnostic.get("path")


class MissingKeyError(LMXError, KeyError):
    pass


class TypeMismatchError(LMXError, TypeError):
    pass


class RangeError(LMXError, OverflowError):
    pass


class ParseError(LMXError, ValueError):
    pass


class AmbiguousError(LMXError):
    pass


class StaleError(LMXError):
    pass


class BusyError(LMXError):
    pass


class ConflictError(LMXError):
    pass


class ContextError(LMXError):
    pass


class ModuleError(LMXError):
    pass


_ERRORS = {
    Status.NOT_FOUND: MissingKeyError,
    Status.TYPE: TypeMismatchError,
    Status.RANGE: RangeError,
    Status.PARSE: ParseError,
    Status.AMBIGUOUS: AmbiguousError,
    Status.STALE: StaleError,
    Status.BUSY: BusyError,
    Status.CONFLICT: ConflictError,
    Status.CONTEXT: ContextError,
    Status.UNAVAILABLE: ModuleError,
}


def _name(key):
    if not isinstance(key, str):
        raise TypeError("expected a string name")
    if "\0" in key:
        raise ValueError("NUL in a terminated name")
    return key.encode("utf-8")


def _long(number):
    if not _abi.LONG_MIN <= number <= _abi.LONG_MAX:
        raise RangeError(Status.RANGE, "integer does not fit C long")
    return number


def _index(index):
    if not isinstance(index, int) or isinstance(index, bool):
        raise TypeError("expected an integer index")
    if not 0 <= index <= _abi.SIZE_MAX:
        raise RangeError(Status.RANGE, "index outside size_t range")
    return index


def _data(source):
    if isinstance(source, str):
        return source.encode("utf-8")
    if isinstance(source, bytes):
        return source
    raise TypeError("expected str or bytes")


class Loader:
    """Serialize loader calls. Network requests require both opt-ins."""

    def __init__(self, path=None):
        self._lib = _abi.load(path)

    def _function(self, name):
        fn = getattr(self._lib, name, None)
        if fn is None:
            raise ModuleError(Status.UNAVAILABLE, f"Missing export {name}")
        return fn

    def check(self):
        return self._function("lmx_loader_check")()

    def apply(self, action, name=None, version=None, folder=None, *, online=False, consent=False):
        args = [None if s is None else _name(s) for s in (name, version, folder)]
        return self._function("lmx_loader_apply")(_name(action), *args, bool(online), bool(consent))

    def list(self, folder=None, *, online=False, consent=False):
        """Return module rows. Pass a row or a slice of this list to install()."""
        fn = self._function("lmx_loader_list")
        path = None if folder is None else _name(folder)
        required = C.c_size_t()
        status = fn(path, online is True, consent is True, None, 0, C.byref(required))
        if status or not required.value:
            raise ModuleError(Status.IO, "Cannot read the module catalogue")
        # The size query may refresh the cache. Render the local copy only.
        for _ in range(2):
            buffer = C.create_string_buffer(required.value)
            status = fn(path, False, False, buffer, len(buffer), C.byref(required))
            if status == 0:
                rows = [tuple(row.split("\t")) for row in buffer.value.decode("utf-8").split("\n") if row]
                if any(len(row) != 9 for row in rows):
                    raise ModuleError(Status.FORMAT, "Invalid module catalogue row")
                return rows
            if status != 1 or required.value <= len(buffer):
                break
        raise ModuleError(Status.IO, "Cannot retrieve the module catalogue")

    def install(self, selection, folder=None, *, online=False, consent=False):
        """Install one or more (name@platform, version) pairs or list() rows with consent=True.

        Return the completed count. On failure, ModuleError.diagnostic includes
        the number of completed entries.
        """
        fn = self._function("lmx_loader_install")
        if isinstance(selection, (tuple, list)) and selection and isinstance(selection[0], str):
            selection = [selection]
        pairs = []
        for row in selection:
            if not isinstance(row, (tuple, list)) or len(row) not in (2, 9):
                raise ValueError("Expected a module pair or catalogue row")
            name, version = map(_name, row[:2])
            if any(not field or any(c in field for c in b"\t\r\n") for field in (name, version)):
                raise ValueError("Invalid module name or version")
            pairs.append(name + b"\t" + version)
        if not pairs:
            raise ValueError("Select at least one module")
        completed = C.c_size_t()
        path = None if folder is None else _name(folder)
        status = fn(b"\n".join(pairs), path, online is True, consent is True, C.byref(completed))
        if status:
            code = Status.IO if consent is True else Status.DENIED
            raise ModuleError(code, "Module installation failed",
                              {"code": code, "status": status, "completed": completed.value})
        return completed.value


class _Owned:
    @property
    def closed(self):
        return self._handle is None

    def __copy__(self):
        raise TypeError("LMX handles cannot be copied")

    def __deepcopy__(self, memo):
        raise TypeError("LMX handles cannot be copied")

    def __enter__(self):
        self._ptr  # Check lifetime before use.
        return self


class Context(_Owned):
    """One caller at a time. Exiting a with block also releases outstanding values."""

    def __init__(self, path=None):
        self._lib = _abi.load(path)
        self._values = {}
        self._diagnosing = False
        self._handle = self._lib.lmx_open(_abi.ABI)
        if not self._handle:
            raise ContextError(Status.CONTEXT, "lmx_open failed")

    @property
    def _ptr(self):
        if self.closed:
            raise ValueError("closed LMX context")
        return self._handle

    def __exit__(self, *exc):
        if self._values:
            self._ptr  # Check lifetime before detaching any values.
            while self._values:
                value, _ = self._values.popitem()
                value.close()
        self.close()

    def close(self):
        """An explicit close reports LMX_BUSY while callers own values."""
        if not self.closed:
            self._check(self._lib.lmx_close(self._ptr))
            self._handle = None

    def _check(self, status):
        if status == Status.OK:
            return
        message = (self._lib.lmx_error(self._ptr) or b"LMX failure").decode("utf-8", "replace")
        diagnostic = {"code": status, "message": message}
        # Copy the snapshot before any later successful operation resets it.
        # A failure during snapshot access must preserve the original error.
        if not self._diagnosing:
            self._diagnosing = True
            try:
                snapshot = self._lib.lmx_diagnostic(self._ptr)
                if snapshot:
                    with self._own(snapshot) as value:
                        for key, item in value.items():
                            if isinstance(item, Value):
                                with item:
                                    item = item.dumps()
                            diagnostic[key] = item
            except (LMXError, ValueError, MemoryError):
                pass
            finally:
                self._diagnosing = False
        raise _ERRORS.get(status, LMXError)(status, message, diagnostic)

    def _own(self, ptr, cls=None):
        if not ptr:
            self._check(self._lib.lmx_status(self._ptr))
            raise RuntimeError("LMX returned a null handle without an error")
        try:
            obj = object.__new__(cls or Value)
            obj._context, obj._handle = self, ptr
            self._values[obj] = None
            return obj
        except BaseException:
            self._lib.lmx_release(ptr)
            raise

    def read(self, source):
        data = _data(source)
        return self._own(self._lib.lmx_read(self._ptr, data, len(data)), Document)

    def message(self, source):
        """Send one UTF-8 LMX message and own the corresponding reply document."""
        ctx, data = self._ptr, _data(source)
        send = getattr(self._lib, "lmx_message", None)
        if send is None:
            raise ModuleError(Status.UNAVAILABLE, "This LMX library does not export lmx_message")
        return self._own(send(ctx, data, len(data)), Document)

    def message_text(self, source):
        """Copy the serialized reply and release all temporary native values."""
        with self.message(source) as reply:
            return reply.dumps()

    def new(self, kind=Kind.STRUCT):
        return self._own(self._lib.lmx_new(self._ptr, Kind(kind)))

    def value(self, data):
        """Copy a Python scalar, mapping or sequence into an independent value."""
        ctx = self._ptr
        if data is None:
            return self.new(Kind.NULL)
        if isinstance(data, bool):
            return self._own(self._lib.lmx_bool(ctx, data))
        if isinstance(data, int):
            return self._own(self._lib.lmx_long(ctx, _long(data)))
        if isinstance(data, float):
            return self._own(self._lib.lmx_double(ctx, data))
        if isinstance(data, str):
            text = data.encode("utf-8")
            return self._own(self._lib.lmx_text(ctx, text, len(text)))
        if isinstance(data, bytes):
            return self._own(self._lib.lmx_bytes(ctx, data, len(data)))
        if not isinstance(data, (dict, list, tuple)):
            raise TypeError(f"unsupported LMX value type {type(data).__name__}")
        result = self.new(Kind.STRUCT if isinstance(data, dict) else Kind.ARRAY)
        try:
            if isinstance(data, dict):
                for name, item in data.items():
                    result.append(item, name)
            else:
                for item in data:
                    result.append(item)
            return result
        except BaseException:
            result.close()
            raise

    def _borrow(self, stack, item):
        if not isinstance(item, Value):
            item = stack.enter_context(self.value(item))
        if item._context is not self:
            raise ContextError(Status.CONTEXT, "value belongs to another context")
        return item._ptr

    def do(self, name, input=None, options=None):
        """Dispatch by name. Pass a value(None) handle for an explicit LMX_NULL."""
        ctx, operation = self._ptr, _name(name)
        cls = {"table.open": Table, "table.select": Table, "mix.open": MixDocument,
               "mix.ranges": Table}.get(name, Value)
        with ExitStack() as stack:
            source = None if input is None else self._borrow(stack, input)
            params = None if options is None else self._borrow(stack, options)
            return self._own(self._lib.lmx_do(ctx, operation, source, params), cls)

    def table(self, value):
        return self.do("table.open", value)

    def mix(self, source):
        return self.do("mix.open", _data(source))


_COMPOSITE = object()


class Value(_Owned):
    """Each instance owns exactly one handle, including results of lookups."""

    def __new__(cls):
        raise TypeError("create LMX values through a Context")

    @property
    def _ptr(self):
        if self.closed:
            raise ValueError("closed LMX value")
        self._context._ptr
        return self._handle

    @property
    def _lib(self):
        return self._context._lib

    def __exit__(self, *exc):
        self.close()

    def close(self):
        if not self.closed:
            self._lib.lmx_release(self._ptr)
            self._handle = None
            self._context._values.pop(self, None)

    def _number(self, function, ctype):
        out = ctype()
        self._context._check(function(self._ptr, C.byref(out)))
        return out.value

    @property
    def kind(self):
        return Kind(self._number(self._lib.lmx_kind, C.c_int))

    def __len__(self):
        return self._number(self._lib.lmx_count, C.c_size_t)

    def as_long(self):
        return self._number(self._lib.lmx_as_long, C.c_long)

    def as_double(self):
        return self._number(self._lib.lmx_as_double, C.c_double)

    def view(self):
        """Return a byte copy independent of the lifetime of this handle."""
        data, size = C.c_void_p(), C.c_size_t()
        self._context._check(self._lib.lmx_view(self._ptr, C.byref(data), C.byref(size)))
        return C.string_at(data, size.value) if size.value else b""

    def dump_bytes(self):
        with self._context._own(self._lib.lmx_write(self._ptr)) as result:
            return result.view()

    def dumps(self):
        return self.dump_bytes().decode("utf-8")

    def at(self, index):
        return self._context._own(self._lib.lmx_at(self._ptr, _index(index)))

    def key(self, index):
        with self._context._own(self._lib.lmx_key(self._ptr, _index(index))) as key:
            return None if key.kind == Kind.NULL else key.view().decode("utf-8")

    def field(self, name):
        return self._context._own(self._lib.lmx_get(self._ptr, _name(name)))

    def nth(self, name, occurrence):
        key = _data(name)
        return self._context._own(self._lib.lmx_nth(self._ptr, key, len(key), _index(occurrence)))

    def scalar(self):
        """Copy one scalar, allowing its original single-literal field wrapper."""
        result = self._copy_scalar()
        if result is _COMPOSITE:
            raise TypeMismatchError(Status.TYPE, "expected a single scalar")
        return result

    def _copy_scalar(self):
        kind = self.kind
        if kind == Kind.STRUCT and len(self) == 1 and self.key(0) is None:
            with self.at(0) as literal:
                return literal._primitive(literal.kind)
        return self._primitive(kind)

    def _primitive(self, kind):
        if kind == Kind.NULL:
            return None
        if kind == Kind.BOOL:
            return bool(self.as_long())
        if kind == Kind.INTEGER:
            return self.as_long()
        if kind == Kind.REAL:
            return self.as_double()
        if kind == Kind.TEXT:
            return self.view().decode("utf-8")
        if kind == Kind.BYTES:
            return self.view()
        return _COMPOSITE

    def _unbox(self):
        """Consume a fresh result unless the caller needs its handle."""
        try:
            result = self._copy_scalar()
        except BaseException:
            self.close()
            raise
        if result is _COMPOSITE:
            return self
        self.close()
        return result

    def __getitem__(self, key):
        value = self.field(key) if isinstance(key, str) else self.at(key)
        return value._unbox()

    def items(self):
        """Yield every occurrence in order. Composite items are owned values."""
        for index in range(len(self)):
            yield self.key(index), self[index]

    def to_dict(self, *, duplicates="error"):
        if duplicates not in ("error", "first", "last"):
            raise ValueError("expected duplicates='error', 'first' or 'last'")
        indices = {}
        for index in range(len(self)):
            key = self.key(index)
            if key in indices:
                if duplicates == "error":
                    raise AmbiguousError(Status.AMBIGUOUS, f"duplicate key {key!r}")
                if duplicates == "first":
                    continue
            indices[key] = index
        with ExitStack() as stack:
            result = {}
            for key, index in indices.items():
                item = self[index]
                if isinstance(item, Value):
                    stack.enter_context(item)
                result[key] = item
            stack.pop_all()
            return result

    def __setitem__(self, name, value):
        ptr, key = self._ptr, _name(name)
        if isinstance(value, int) and not isinstance(value, bool):
            self._context._check(self._lib.lmx_put_long(ptr, key, _long(value)))
            return
        with ExitStack() as stack:
            item = self._context._borrow(stack, value)
            self._context._check(self._lib.lmx_put(ptr, key, item))

    def append(self, value, name=None):
        ptr, key = self._ptr, None if name is None else _name(name)
        with ExitStack() as stack:
            item = self._context._borrow(stack, value)
            self._context._check(self._lib.lmx_append(ptr, key, item))

    def erase(self, index):
        self._context._check(self._lib.lmx_erase(self._ptr, _index(index)))

    def bind(self, name):
        return self._context._own(self._lib.lmx_bind(self._ptr, _name(name)), Method)


class Document(Value):
    """Root returned by Context.read or Context.message."""


class Method(Value):
    def __call__(self, *args, **kwargs):
        method = self._ptr
        with ExitStack() as stack:
            args = [self._context._borrow(stack, arg) for arg in args]
            argv = (_abi.Val * len(args))(*args) if args else None
            named = self._context._borrow(stack, kwargs) if kwargs else None
            return self._context._own(self._lib.lmx_invoke(method, len(args), argv, named))


class Table(Value):
    def cell(self, row, column):
        options = {"row": row, "column": column}
        return self._context.do("table.cell", self, options)._unbox()

    def _indices(self, operation, options):
        indices = []
        with self._context.do(operation, self, options) as rows:
            for index in range(len(rows)):
                with rows.at(index) as value:
                    indices.append(value.as_long())
        return indices

    def find(self, key):
        return self._indices("table.find", {"key": key})

    def where(self, column, op, value):
        return self._indices("table.where", {"column": column, "op": op, "value": value})

    def order(self, column, descending=False):
        return self._indices("table.order", {"column": column, "descending": descending})

    def sum(self, column):
        with self._context.do("table.sum", self, {"column": column}) as result:
            return result.scalar()

    def select(self, rows=None, columns=None):
        options = {}
        if rows is not None:
            options["rows"] = rows
        if columns is not None:
            options["columns"] = columns
        return self._context.do("table.select", self, options or None)


class MixDocument(Document):
    def ranges(self):
        return self._context.do("mix.ranges", self)

    def dump_bytes(self):
        with self._context.do("mix.write", self) as result:
            return result.view()
