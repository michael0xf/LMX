# Zig · LMX ABI 1

Run `sh check.sh /path/to/LMX-Embedded` with Zig 0.15.2 on Linux or macOS.
Import `lmx.zig` and use the SDK headers and library with
`-lc -I /path/to/LMX-Embedded -L /path/to/LMX-Embedded -llmx`.

~~~zig
var ctx = try lmx.Context.open();
defer ctx.close() catch @panic("unfinished LMX work");
const reply = try ctx.request(allocator, source);
defer allocator.free(reply);
~~~

Keep a single owner for each Context and Value. Pass a pointer when
borrowing and release each returned Value once. Close the context last.
If close returns Busy, the context stays open. Serialize access to a
context. For direct field access use `message` and `defer reply.release()`.
Free the slices returned by request, dump, view and errorText with
the allocator supplied to the call. null omits an argument and
`ctx.new(.null_value)` creates an explicit null.
