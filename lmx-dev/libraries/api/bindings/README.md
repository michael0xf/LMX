# LMX Embedded · ABI 1

All clients use one native library. Choose the directory for your host
language. Each package exposes the 32 document, message and operation
functions and the two optional loader calls. The C headers are the
source of the ABI. TypeScript uses the Node.js implementation, Kotlin
uses Java and the three .NET clients share one managed library.

## Adapters and examples

The links below open the setup guide and an example for each host.
The method name at the end of each line returns a copy of the reply.

- **C** · `lmx.h`, `message.c` and `actors.c` in the SDK root · `lmx_message`, then `lmx_write` and `lmx_view`
- **C++** · [C++11](cpp/README.md) · [Example](cpp/check.cpp) · `message_text`
- **Python** · `lmx/` in the SDK root · `message_text`
- **C#** · [.NET](dotnet/README.md) · [Example](dotnet/CSharp/Program.cs) · `MessageText`
- **JavaScript** · [Node.js](node/README.md) · [Example](node/test.js) · `messageText`
- **TypeScript** · [Node.js](node/README.md) · [Example](node/test.ts) · `messageText`
- **Java** · [JVM](jvm/README.md) · [Example](jvm/Example.java) · `messageText`
- **PowerShell** · [.NET](dotnet/README.md) · [Example](dotnet/Example.ps1) · `MessageText`
- **Go** · [cgo](go/README.md) · [Example](go/lmx_test.go) · `Request`
- **PHP** · [FFI](php/README.md) · [Example](php/test.php) · `messageText`
- **Rust** · [Rust 2021](rust/README.md) · [Example](rust/src/lib.rs#L323) · `request`
- **Kotlin** · [JVM](jvm/README.md) · [Example](jvm/Example.kt) · `messageText`
- **LuaJIT** · [FFI](luajit/README.md) · [Example](luajit/test.lua) · `message_text`
- **Swift** · [Swift](swift/README.md) · [Example](swift/main.swift) · `request`
- **Ruby** · [Fiddle](ruby/README.md) · [Example](ruby/test.rb) · `message_text`
- **Dart and Flutter Native** · [dart:ffi](dart/README.md) · [Example](dart/example/check.dart) · `messageText`
- **Visual Basic .NET** · [.NET](dotnet/README.md) · [Example](dotnet/VisualBasic/Program.vb) · `MessageText`
- **Zig** · [Zig](zig/README.md) · [Example](zig/check.zig) · `request`
- **Julia** · [Libdl](julia/README.md) · [Example](julia/test.jl) · `message_text`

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
