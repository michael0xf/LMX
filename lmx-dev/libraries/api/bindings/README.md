# LMX Embedded · ABI 1

All clients use one native library. Choose the directory for your host
language. Each package exposes the 32 document, message and operation
functions and the two optional loader calls. The C headers are the
source of the ABI. TypeScript uses the Node.js implementation, Kotlin
uses Java and the three .NET clients share one managed library.

| Host | Package and working example | Reply copied into host memory |
| --- | --- | --- |
| C | lmx.h, message.c, actors.c in the SDK root | lmx_message, then lmx_write and lmx_view |
| C++ | [C++11](cpp/README.md) | message_text |
| Python | lmx/ and example.py in the SDK root | message_text |
| C#, Visual Basic .NET, PowerShell | [.NET](dotnet/README.md) | MessageText |
| JavaScript, TypeScript | [Node.js](node/README.md) | messageText |
| Java, Kotlin | [JVM](jvm/README.md) | messageText |
| Go | [cgo](go/README.md) | Request |
| PHP | [FFI](php/README.md) | messageText |
| Rust | [Rust](rust/README.md) | request |
| LuaJIT | [LuaJIT](luajit/README.md) | message_text |
| Swift | [Swift](swift/README.md) | request |
| Ruby | [Fiddle](ruby/README.md) | message_text |
| Dart, Flutter Native | [dart:ffi](dart/README.md) | messageText |
| Zig | [Zig](zig/README.md) | request |
| Julia | [Julia](julia/README.md) | message_text |

## One request from any host

~~~lmx
message:
    id: "app-1"
    limit: 7200000
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "about"
~~~

`limit` is optional. It raises the current root actor's turn limit in
milliseconds only if the number is larger. The sample action `about`
reports the effective limit. The setting belongs to the context. It
does not set a timeout on the host call or on waiting for a reply.

Serialize calls on each context, including cleanup. The string helpers
copy the reply and release temporary LMX values before returning. Zig
callers own the resulting slice. For a document use the language's
message method and its normal scoped cleanup. Borrowed C pointers are
valid only under the conditions in the ABI. An actor collection can
happen before a client finishes reading an independent reply.

## Checking an extracted SDK

Use `python3 -B bindings/check_abi.py` to check the source manifest,
generated declarations and export names. This static check complements
the native examples. The individual check.sh scripts take the absolute
SDK directory. The scripting clients share `bindings/check_scripts.sh`,
which takes the absolute path to the shared library. Install the runtime
dependencies listed in each package before running its tests.
