const lmx = @import("lmx.zig");
const t = @import("std").testing;

test "Compact document and unavailable application handler" {
    var c = try lmx.Context.open();
    defer c.close() catch @panic("live handles");
    var doc = try c.read("pages: 41\n");
    defer doc.release();
    var n = try doc.get("pages");
    defer n.release();
    try doc.putLong("pages", try n.asLong() + 1);
    const out = try doc.dump(t.allocator);
    defer t.allocator.free(out);
    try t.expectEqualStrings("pages: 42", out);
    const request = "message:\n    id: \"zig\"\n    expression:\n" ++
        "        invoke:\n            method: \"tools/list\"\n";
    try t.expectError(error.Unavailable, c.request(t.allocator, request));
}
