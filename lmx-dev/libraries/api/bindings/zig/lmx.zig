//! LMX ABI 1. Context and Value are owning handles. Move, never duplicate
//! them, and defer release of each Value before closing the Context.
const std = @import("std");
const Allocator = std.mem.Allocator;
pub const c = @cImport({
    @cInclude("lmx.h");
    @cInclude("lmx_loader.h");
});
pub const Kind = enum(c_int) { null_value = c.LMX_NULL, boolean = c.LMX_BOOL, integer = c.LMX_INTEGER, real = c.LMX_REAL, text = c.LMX_TEXT, bytes = c.LMX_BYTES, structure = c.LMX_STRUCT, array = c.LMX_ARRAY, link = c.LMX_LINK, method = c.LMX_METHOD, resource = c.LMX_RESOURCE, other = c.LMX_OTHER, _ };
pub const Error = error{
    WrongABI,
    OpenFailed,
    Closed,
    NotFound,
    Type,
    Range,
    Parse,
    Ambiguous,
    Stale,
    Busy,
    Limit,
    Memory,
    ContextMismatch,
    Denied,
    Unavailable,
    Format,
    IO,
    Foreign,
    Cancelled,
    UnknownOutcome,
    Argument,
    Conflict,
    UnknownStatus,
};
fn failure(status: c_int) Error {
    return switch (status) {
        c.LMX_NOT_FOUND => error.NotFound,
        c.LMX_TYPE => error.Type,
        c.LMX_RANGE => error.Range,
        c.LMX_PARSE => error.Parse,
        c.LMX_AMBIGUOUS => error.Ambiguous,
        c.LMX_STALE => error.Stale,
        c.LMX_BUSY => error.Busy,
        c.LMX_LIMIT => error.Limit,
        c.LMX_MEMORY => error.Memory,
        c.LMX_CONTEXT => error.ContextMismatch,
        c.LMX_DENIED => error.Denied,
        c.LMX_UNAVAILABLE => error.Unavailable,
        c.LMX_FORMAT => error.Format,
        c.LMX_IO => error.IO,
        c.LMX_FOREIGN => error.Foreign,
        c.LMX_CANCELLED => error.Cancelled,
        c.LMX_UNKNOWN_OUTCOME => error.UnknownOutcome,
        c.LMX_ARGUMENT => error.Argument,
        c.LMX_CONFLICT => error.Conflict,
        else => error.UnknownStatus,
    };
}
fn check(status: c_int) Error!void {
    if (status != c.LMX_OK) return failure(status);
}
fn name(s: [:0]const u8) Error![*:0]const u8 {
    if (std.mem.indexOfScalar(u8, s, 0) != null) return error.Argument;
    return s.ptr;
}
fn nullable(s: ?[:0]const u8) Error!?[*:0]const u8 {
    if (s) |x| return try name(x);
    return null;
}
fn own(ctx: *c.lmx_ctx, v: ?*c.lmx_val) Error!Value {
    return .{ .ctx = ctx, .raw = v orelse return failure(c.lmx_status(ctx)) };
}
fn borrow(ctx: *c.lmx_ctx, v: ?*const Value) Error!?*c.lmx_val {
    if (v) |x| {
        if (x.ctx != ctx) return error.Foreign;
        return try x.ptr();
    }
    return null;
}
pub fn abi() c_ulong {
    return c.lmx_abi();
}

pub const Context = struct {
    raw: ?*c.lmx_ctx,
    pub fn open() Error!Context {
        if (abi() != c.LMX_ABI_1) return error.WrongABI;
        return .{ .raw = c.lmx_open(c.LMX_ABI_1) orelse return error.OpenFailed };
    }
    fn ptr(self: *const Context) Error!*c.lmx_ctx {
        return self.raw orelse error.Closed;
    }
    pub fn close(self: *Context) Error!void {
        if (self.raw) |p| {
            try check(c.lmx_close(p));
            self.raw = null;
        }
    }
    pub fn status(self: *const Context) Error!c_int {
        return c.lmx_status(try self.ptr());
    }
    pub fn errorText(self: *const Context, allocator: Allocator) ![]u8 {
        return allocator.dupe(u8, std.mem.span(c.lmx_error(try self.ptr())));
    }
    pub fn diagnostic(self: *const Context) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_diagnostic(p));
    }
    pub fn read(self: *const Context, src: []const u8) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_read(p, src.ptr, src.len));
    }
    pub fn message(self: *const Context, src: []const u8) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_message(p, src.ptr, src.len));
    }
    /// Caller owns the copied UTF-8 reply.
    pub fn request(self: *const Context, allocator: Allocator, src: []const u8) ![]u8 {
        var reply = try self.message(src);
        defer reply.release();
        return reply.dump(allocator);
    }
    pub fn new(self: *const Context, k: Kind) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_new(p, @intFromEnum(k)));
    }
    pub fn long(self: *const Context, x: c_long) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_long(p, x));
    }
    pub fn double(self: *const Context, x: f64) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_double(p, x));
    }
    pub fn boolean(self: *const Context, x: bool) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_bool(p, @intFromBool(x)));
    }
    pub fn text(self: *const Context, x: []const u8) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_text(p, x.ptr, x.len));
    }
    pub fn bytes(self: *const Context, x: []const u8) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_bytes(p, x.ptr, x.len));
    }
    pub fn call(self: *const Context, op: [:0]const u8, input: ?*const Value, options: ?*const Value) Error!Value {
        const p = try self.ptr();
        return own(p, c.lmx_do(p, try name(op), try borrow(p, input), try borrow(p, options)));
    }
};

pub const Value = struct {
    ctx: *c.lmx_ctx,
    raw: ?*c.lmx_val,
    fn ptr(self: *const Value) Error!*c.lmx_val {
        return self.raw orelse error.Closed;
    }
    pub fn release(self: *Value) void {
        if (self.raw) |p| {
            c.lmx_release(p);
            self.raw = null;
        }
    }
    pub fn write(self: *const Value) Error!Value {
        return own(self.ctx, c.lmx_write(try self.ptr()));
    }
    pub fn dump(self: *const Value, allocator: Allocator) ![]u8 {
        var s = try self.write();
        defer s.release();
        return s.view(allocator);
    }
    pub fn kind(self: *const Value) Error!Kind {
        var k: c_int = undefined;
        try check(c.lmx_kind(try self.ptr(), &k));
        return @enumFromInt(k);
    }
    pub fn count(self: *const Value) Error!usize {
        var n: usize = undefined;
        try check(c.lmx_count(try self.ptr(), &n));
        return n;
    }
    pub fn at(self: *const Value, i: usize) Error!Value {
        return own(self.ctx, c.lmx_at(try self.ptr(), i));
    }
    pub fn key(self: *const Value, i: usize) Error!Value {
        return own(self.ctx, c.lmx_key(try self.ptr(), i));
    }
    pub fn get(self: *const Value, k: [:0]const u8) Error!Value {
        return own(self.ctx, c.lmx_get(try self.ptr(), try name(k)));
    }
    pub fn nth(self: *const Value, k: []const u8, i: usize) Error!Value {
        return own(self.ctx, c.lmx_nth(try self.ptr(), k.ptr, k.len, i));
    }
    pub fn asLong(self: *const Value) Error!c_long {
        var n: c_long = undefined;
        try check(c.lmx_as_long(try self.ptr(), &n));
        return n;
    }
    pub fn asDouble(self: *const Value) Error!f64 {
        var x: f64 = undefined;
        try check(c.lmx_as_double(try self.ptr(), &x));
        return x;
    }
    /// Return a copy that remains valid after the next edit.
    pub fn view(self: *const Value, allocator: Allocator) ![]u8 {
        var p: ?*const anyopaque = null;
        var n: usize = 0;
        try check(c.lmx_view(try self.ptr(), &p, &n));
        if (n == 0) return allocator.alloc(u8, 0);
        const data: [*]const u8 = @ptrCast(p orelse return error.Range);
        return allocator.dupe(u8, data[0..n]);
    }
    pub fn putLong(self: *const Value, k: [:0]const u8, x: c_long) Error!void {
        try check(c.lmx_put_long(try self.ptr(), try name(k), x));
    }
    pub fn put(self: *const Value, k: [:0]const u8, x: *const Value) Error!void {
        try check(c.lmx_put(try self.ptr(), try name(k), try borrow(self.ctx, x)));
    }
    pub fn append(self: *const Value, k: ?[:0]const u8, x: *const Value) Error!void {
        try check(c.lmx_append(try self.ptr(), try nullable(k), try borrow(self.ctx, x)));
    }
    pub fn erase(self: *const Value, i: usize) Error!void {
        try check(c.lmx_erase(try self.ptr(), i));
    }
    pub fn bind(self: *const Value, method: [:0]const u8) Error!Value {
        return own(self.ctx, c.lmx_bind(try self.ptr(), try name(method)));
    }
    pub fn invoke(self: *const Value, allocator: Allocator, args: []const *const Value, named: ?*const Value) !Value {
        const p = try self.ptr();
        const a = try allocator.alloc(?*c.lmx_val, args.len);
        defer allocator.free(a);
        for (args, 0..) |v, i| a[i] = try borrow(self.ctx, v);
        return own(self.ctx, c.lmx_invoke(p, a.len, if (a.len == 0) null else a.ptr, try borrow(self.ctx, named)));
    }
};
var loader = std.Thread.Mutex{};
pub fn loaderCheck() c_int {
    loader.lock();
    defer loader.unlock();
    return c.lmx_loader_check();
}
pub fn loaderList(buffer: []u8, required: *usize, folder: ?[:0]const u8, online: bool, consent: bool) Error!c_int {
    loader.lock();
    defer loader.unlock();
    return c.lmx_loader_list(try nullable(folder), @intFromBool(online), @intFromBool(consent), if (buffer.len == 0) null else buffer.ptr, buffer.len, required);
}
pub fn loaderInstall(selection: [:0]const u8, completed: *usize, folder: ?[:0]const u8, online: bool, consent: bool) Error!c_int {
    loader.lock();
    defer loader.unlock();
    return c.lmx_loader_install(try name(selection), try nullable(folder), @intFromBool(online), @intFromBool(consent), completed);
}
pub fn loaderApply(action: [:0]const u8, package: ?[:0]const u8, version: ?[:0]const u8, folder: ?[:0]const u8, online: bool, consent: bool) Error!c_int {
    loader.lock();
    defer loader.unlock();
    return c.lmx_loader_apply(try name(action), try nullable(package), try nullable(version), try nullable(folder), @intFromBool(online), @intFromBool(consent));
}
