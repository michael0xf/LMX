import 'dart:convert';
import 'dart:ffi';
import 'dart:typed_data';
import 'package:ffi/ffi.dart';

part 'abi.dart';

final class LmxException implements Exception {
  final int code;
  final String message;
  const LmxException(this.code, this.message);
  @override
  String toString() => 'LMX $code $message';
}

enum Kind {
  nullValue,
  boolean,
  integer,
  real,
  text,
  bytes,
  structure,
  array,
  link,
  method,
  resource,
  other;

  int get code => index + 1;
}

Pointer<Utf8> _name(Arena arena, String? s) {
  if (s == null) return nullptr;
  if (s.contains('\x00')) throw ArgumentError('NUL in LMX name');
  return s.toNativeUtf8(allocator: arena);
}

Pointer<Uint8> _data(Arena arena, Uint8List data) {
  final p = arena<Uint8>(data.length + 1);
  p.asTypedList(data.length).setAll(0, data);
  p[data.length] = 0;
  return p;
}

int _index(int i) {
  if (i < 0 || (sizeOf<Size>() == 4 && i > 0xffffffff)) {
    throw RangeError.value(i);
  }
  return i;
}

int _long(int x) {
  if (sizeOf<Long>() == 4 && x.toSigned(32) != x) throw RangeError.value(x);
  return x;
}

/// Keep one context on one isolate. Close it in finally or call Context.use.
final class Context {
  final _Api _api;
  late Ptr _handle;
  final _values = <Value>{};

  Context.fromLibrary(DynamicLibrary library) : _api = _Api(library) {
    if (abi != 1) throw StateError('Expected LMX ABI 1');
    _handle = _api.lmx_open(1);
    if (_handle == nullptr) throw const LmxException(10, 'lmx_open failed');
  }

  Context(String path) : this.fromLibrary(DynamicLibrary.open(path));

  static T use<T>(String path, T Function(Context) body) {
    final c = Context(path);
    try {
      return body(c);
    } finally {
      c.close();
    }
  }

  int get abi => _api.lmx_abi();
  Ptr get _ptr {
    if (_handle == nullptr) throw StateError('Closed LMX context');
    return _handle;
  }

  int get status => _api.lmx_status(_ptr);
  String get error {
    final p = _api.lmx_error(_ptr);
    return p == nullptr ? '' : p.toDartString();
  }

  Value diagnostic() => _own(_api.lmx_diagnostic(_ptr));

  void _check(int code) {
    if (code != 0) throw LmxException(code, error);
  }

  Ptr _borrow(Value? value) {
    if (value == null) return nullptr;
    if (value._ctx != this) throw ArgumentError('Different LMX contexts');
    return value._ptr;
  }

  Value _own(Ptr p) {
    if (p == nullptr) {
      _check(status);
      throw StateError('Missing LMX value');
    }
    final value = Value._(this, p);
    _values.add(value);
    return value;
  }

  Value read(String source) => using((a) {
        final bytes = utf8.encode(source);
        return _own(_api.lmx_read(_ptr, _data(a, bytes).cast(), bytes.length));
      });

  Value message(String source) => using((a) {
        final bytes = utf8.encode(source);
        return _own(
            _api.lmx_message(_ptr, _data(a, bytes).cast(), bytes.length));
      });

  String messageText(String source) {
    final result = message(source);
    try {
      return result.dumps();
    } finally {
      result.close();
    }
  }

  Value create([Kind kind = Kind.structure]) =>
      _own(_api.lmx_new(_ptr, kind.code));
  Value integer(int x) => _own(_api.lmx_long(_ptr, _long(x)));
  Value real(double x) => _own(_api.lmx_double(_ptr, x));
  Value boolean(bool x) => _own(_api.lmx_bool(_ptr, x ? 1 : 0));
  Value text(String s) => using((a) {
        final bytes = utf8.encode(s);
        return _own(_api.lmx_text(_ptr, _data(a, bytes).cast(), bytes.length));
      });
  Value bytes(Uint8List b) =>
      using((a) => _own(_api.lmx_bytes(_ptr, _data(a, b).cast(), b.length)));

  Value operate(String operation, {Value? input, Value? options}) =>
      using((a) => _own(_api.lmx_do(
          _ptr, _name(a, operation), _borrow(input), _borrow(options))));

  int loaderCheck() => _api.lmx_loader_check();
  String loaderList({String? folder, bool online = false, bool consent = false}) =>
      using((a) {
        final path = _name(a, folder);
        final n = a<Size>();
        final rc = _api.lmx_loader_list(
            path, online ? 1 : 0, consent ? 1 : 0, nullptr, 0, n);
        if (rc != 0 || n.value == 0) {
          throw const LmxException(14, 'Cannot read module catalogue');
        }
        final bytes = a<Uint8>(n.value);
        if (_api.lmx_loader_list(path, 0, 0, bytes.cast(), n.value, n) != 0) {
          throw const LmxException(14, 'Cannot retrieve module catalogue');
        }
        return utf8.decode(bytes.asTypedList(n.value - 1));
      });
  ({int status, int completed}) loaderInstall(String selection,
          {String? folder, bool online = false, bool consent = false}) =>
      using((a) {
        final completed = a<Size>();
        final status = _api.lmx_loader_install(_name(a, selection),
            _name(a, folder), online ? 1 : 0, consent ? 1 : 0, completed);
        return (status: status, completed: completed.value);
      });
  int loaderApply(String action,
          {String? name,
          String? version,
          String? folder,
          bool online = false,
          bool consent = false}) =>
      using((a) => _api.lmx_loader_apply(
          _name(a, action),
          _name(a, name),
          _name(a, version),
          _name(a, folder),
          online ? 1 : 0,
          consent ? 1 : 0));

  void close() {
    if (_handle == nullptr) return;
    while (_values.isNotEmpty) {
      _values.last.close();
    }
    _check(_api.lmx_close(_ptr));
    _handle = nullptr;
  }
}

final class Value {
  final Context _ctx;
  Ptr _handle;
  Value._(this._ctx, this._handle);

  _Api get _api => _ctx._api;
  Ptr get _ptr {
    if (_handle == nullptr) throw StateError('Closed LMX value');
    return _handle;
  }

  Kind get kind => using((a) {
        final k = a<Int>();
        _ctx._check(_api.lmx_kind(_ptr, k));
        return Kind.values[k.value - 1];
      });

  int get count => using((a) {
        final n = a<Size>();
        _ctx._check(_api.lmx_count(_ptr, n));
        return n.value;
      });

  Value at(int i) => _ctx._own(_api.lmx_at(_ptr, _index(i)));
  Value key(int i) => _ctx._own(_api.lmx_key(_ptr, _index(i)));
  Value get(String key) =>
      using((a) => _ctx._own(_api.lmx_get(_ptr, _name(a, key))));
  Value nth(String key, int occurrence) => using((a) {
        final bytes = utf8.encode(key);
        return _ctx._own(_api.lmx_nth(
            _ptr, _data(a, bytes).cast(), bytes.length, _index(occurrence)));
      });

  int asLong() => using((a) {
        final x = a<Long>();
        _ctx._check(_api.lmx_as_long(_ptr, x));
        return x.value;
      });
  double asDouble() => using((a) {
        final x = a<Double>();
        _ctx._check(_api.lmx_as_double(_ptr, x));
        return x.value;
      });

  Uint8List view() => using((a) {
        final p = a<Ptr>();
        final n = a<Size>();
        _ctx._check(_api.lmx_view(_ptr, p, n));
        return n.value == 0
            ? Uint8List(0)
            : Uint8List.fromList(p.value.cast<Uint8>().asTypedList(n.value));
      });

  Value write() => _ctx._own(_api.lmx_write(_ptr));
  String dumps() {
    final data = write();
    try {
      return utf8.decode(data.view());
    } finally {
      data.close();
    }
  }

  void putLong(String key, int x) => using(
      (a) => _ctx._check(_api.lmx_put_long(_ptr, _name(a, key), _long(x))));
  void put(String key, Value value) => using((a) =>
      _ctx._check(_api.lmx_put(_ptr, _name(a, key), _ctx._borrow(value))));
  void append(Value value, {String? key}) => using((a) =>
      _ctx._check(_api.lmx_append(_ptr, _name(a, key), _ctx._borrow(value))));
  void erase(int i) => _ctx._check(_api.lmx_erase(_ptr, _index(i)));
  Value bind(String name) =>
      using((a) => _ctx._own(_api.lmx_bind(_ptr, _name(a, name))));
  Value invoke(List<Value> args, {Value? named}) => using((a) {
        final argv = args.isEmpty ? nullptr.cast<Ptr>() : a<Ptr>(args.length);
        for (var i = 0; i < args.length; ++i) {
          argv[i] = _ctx._borrow(args[i]);
        }
        return _ctx._own(
            _api.lmx_invoke(_ptr, args.length, argv, _ctx._borrow(named)));
      });

  void close() {
    if (_handle == nullptr) return;
    _api.lmx_release(_handle);
    _handle = nullptr;
    _ctx._values.remove(this);
  }
}
