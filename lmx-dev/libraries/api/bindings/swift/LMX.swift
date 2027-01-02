import CLMX
import Foundation

public struct LMXError: Error, CustomStringConvertible {
  public let code: CInt
  public let message: String
  public var description: String { "LMX \(code) — \(message)" }
  fileprivate static let stale = LMXError(code: 6, message: "Handle is closed")
  fileprivate static let argument = LMXError(code: 18, message: "NUL in C string")
}

public enum Kind: CInt {
  case null = 1
  case boolean, integer, real, text, bytes, structure, array, link, method, resource, other
}

private func withName<T>(_ value: String?, _ body: (UnsafePointer<CChar>?) throws -> T) throws -> T
{
  guard let value else { return try body(nil) }
  guard !value.utf8.contains(0) else { throw LMXError.argument }
  return try value.withCString { try body($0) }
}

/// Confine a context and its values to one caller at a time.
public final class Context {
  private var raw: OpaquePointer?
  public static var abi: CUnsignedLong { lmx_abi() }

  public init() throws {
    guard Self.abi == LMX_ABI_1, let p = lmx_open(CUnsignedLong(LMX_ABI_1)) else {
      throw LMXError(code: 10, message: "Cannot open ABI 1")
    }
    raw = p
  }

  deinit { try? close() }

  /// A busy context remains open until its outstanding values are released.
  public func close() throws {
    guard let raw else { return }
    try check(lmx_close(raw))
    self.raw = nil
  }

  private func handle() throws -> OpaquePointer {
    guard let raw else { throw LMXError.stale }
    return raw
  }

  public var lastError: LMXError {
    guard let raw else { return .stale }
    return LMXError(
      code: lmx_status(raw), message: lmx_error(raw).map { String(cString: $0) } ?? "")
  }

  fileprivate func check(_ rc: CInt) throws {
    if rc != 0 { throw LMXError(code: rc, message: lastError.message) }
  }

  fileprivate func own(_ ptr: OpaquePointer?) throws -> Value {
    guard let ptr else { throw lastError }
    return Value(self, ptr)
  }

  fileprivate func borrow(_ value: Value?) throws -> OpaquePointer? {
    guard let value else { return nil }
    guard value.context === self else {
      throw LMXError(code: 15, message: "Value from another context")
    }
    return try value.handle()
  }

  public func diagnostic() throws -> Value { try own(lmx_diagnostic(handle())) }
  public func new(_ kind: Kind) throws -> Value { try own(lmx_new(handle(), kind.rawValue)) }
  public func long(_ n: CLong) throws -> Value { try own(lmx_long(handle(), n)) }
  public func double(_ n: Double) throws -> Value { try own(lmx_double(handle(), n)) }
  public func boolean(_ b: Bool) throws -> Value { try own(lmx_bool(handle(), b ? 1 : 0)) }

  public func text(_ s: String) throws -> Value {
    try s.withCString { try own(lmx_text(handle(), $0, s.utf8.count)) }
  }
  public func bytes(_ data: [UInt8]) throws -> Value {
    try data.withUnsafeBytes { try own(lmx_bytes(handle(), $0.baseAddress, $0.count)) }
  }
  public func read(_ source: String) throws -> Value {
    try source.withCString { try own(lmx_read(handle(), $0, source.utf8.count)) }
  }
  public func message(_ source: String) throws -> Value {
    try source.withCString { try own(lmx_message(handle(), $0, source.utf8.count)) }
  }
  public func request(_ source: String) throws -> String {
    let reply = try message(source)
    defer { reply.release() }
    return try reply.dump()
  }
  public func call(_ operation: String, input: Value? = nil, options: Value? = nil) throws -> Value
  {
    defer { withExtendedLifetime((input, options)) {} }
    return try withName(operation) {
      try own(lmx_do(handle(), $0, borrow(input), borrow(options)))
    }
  }
}

/// ARC owns one native reference, including values returned by lookups.
public final class Value {
  fileprivate let context: Context
  private var raw: OpaquePointer?

  fileprivate init(_ context: Context, _ raw: OpaquePointer) {
    self.context = context
    self.raw = raw
  }

  deinit { release() }

  public func release() {
    guard let raw else { return }
    lmx_release(raw)
    self.raw = nil
  }

  fileprivate func handle() throws -> OpaquePointer {
    guard let raw else { throw LMXError.stale }
    return raw
  }

  public func kind() throws -> Kind {
    var k: CInt = 0
    try context.check(lmx_kind(handle(), &k))
    return Kind(rawValue: k) ?? .other
  }
  public func count() throws -> Int {
    var n = 0
    try context.check(lmx_count(handle(), &n))
    return n
  }
  public func at(_ index: Int) throws -> Value { try context.own(lmx_at(handle(), index)) }
  public func key(_ index: Int) throws -> Value { try context.own(lmx_key(handle(), index)) }
  public func get(_ key: String) throws -> Value {
    try withName(key) { try context.own(lmx_get(handle(), $0)) }
  }
  public func nth(_ key: String, _ occurrence: Int) throws -> Value {
    try key.withCString { try context.own(lmx_nth(handle(), $0, key.utf8.count, occurrence)) }
  }
  public func asLong() throws -> CLong {
    var n: CLong = 0
    try context.check(lmx_as_long(handle(), &n))
    return n
  }
  public func asDouble() throws -> Double {
    var n = 0.0
    try context.check(lmx_as_double(handle(), &n))
    return n
  }

  /// The returned bytes remain valid after the next ABI call.
  public func view() throws -> [UInt8] {
    var data: UnsafeRawPointer?
    var size = 0
    try context.check(lmx_view(handle(), &data, &size))
    return Array(UnsafeRawBufferPointer(start: data, count: size))
  }

  public func write() throws -> Value { try context.own(lmx_write(handle())) }
  public func dump() throws -> String {
    let data = try write()
    defer { data.release() }
    return try String(decoding: data.view(), as: UTF8.self)
  }

  public func putLong(_ key: String, _ n: CLong) throws {
    try withName(key) { try context.check(lmx_put_long(handle(), $0, n)) }
  }
  public func put(_ key: String, _ value: Value) throws {
    defer { withExtendedLifetime(value) {} }
    try withName(key) { try context.check(lmx_put(handle(), $0, context.borrow(value))) }
  }
  public func append(_ key: String?, _ value: Value) throws {
    defer { withExtendedLifetime(value) {} }
    try withName(key) { try context.check(lmx_append(handle(), $0, context.borrow(value))) }
  }
  public func erase(_ index: Int) throws { try context.check(lmx_erase(handle(), index)) }

  public func bind(_ name: String) throws -> Value {
    try withName(name) { try context.own(lmx_bind(handle(), $0)) }
  }
  public func invoke(_ args: [Value] = [], named: Value? = nil) throws -> Value {
    defer { withExtendedLifetime((args, named)) {} }
    let pointers = try args.map { try context.borrow($0) }
    return try pointers.withUnsafeBufferPointer {
      try context.own(lmx_invoke(handle(), $0.count, $0.baseAddress, context.borrow(named)))
    }
  }
}

public enum Loader {
  private static let lock = NSLock()

  public static func check() -> CInt {
    lock.lock()
    defer { lock.unlock() }
    return lmx_loader_check()
  }

  public static func list(
    _ buffer: inout [UInt8], folder: String? = nil, online: Bool = false, consent: Bool = false
  ) throws -> (status: CInt, required: Int) {
    lock.lock()
    defer { lock.unlock() }
    var required = 0
    let status = try withName(folder) { path in
      buffer.withUnsafeMutableBytes { (bytes: UnsafeMutableRawBufferPointer) in
        lmx_loader_list(path, online ? 1 : 0, consent ? 1 : 0,
                        bytes.isEmpty ? nil : bytes.baseAddress, bytes.count, &required)
      }
    }
    return (status, required)
  }

  public static func install(
    _ selection: String, folder: String? = nil, online: Bool = false, consent: Bool = false
  ) throws -> (status: CInt, completed: Int) {
    lock.lock()
    defer { lock.unlock() }
    var completed = 0
    let status = try withName(selection) { pairs in
      try withName(folder) { path in
        lmx_loader_install(pairs, path, online ? 1 : 0, consent ? 1 : 0, &completed)
      }
    }
    return (status, completed)
  }

  public static func apply(
    _ action: String, name: String? = nil, version: String? = nil,
    folder: String? = nil, online: Bool = false, consent: Bool = false
  ) throws -> CInt {
    lock.lock()
    defer { lock.unlock() }
    return try withName(action) { a in
      try withName(name) { n in
        try withName(version) { v in
          try withName(folder) { f in
            lmx_loader_apply(a, n, v, f, online ? 1 : 0, consent ? 1 : 0)
          }
        }
      }
    }
  }
}
