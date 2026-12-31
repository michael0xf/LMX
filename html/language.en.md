# The LMX language

1. [Grammar](read.html?doc=grammar&lang=en) — how to write data, expressions and Mix markup.
2. [Semantics](read.html?doc=semantics&lang=en) — values, types, calls and execution.
3. [Semantics through examples](read.html?doc=guide&lang=en) — from declarations to changes in a running program.
4. [Types and implementations](read.html?doc=operators%2Ftypes.en.md&lang=en) — primitive types and their implementation code.
5. [Source code examples](examples.html?lang=en) — calls, binding, arrays, expressions and failure handling.
6. [Language operators](operators.html?lang=en) — basic operators and a reference organized by group.
7. [Comparative examples of design pattern implementations in LMX](patterns.html?lang=en)
8. [Project repository](https://github.com/michael0xf/LMX)
9. [LMX project documents](index.html?lang=en#project-documents)
10. [LMX Embedded and adapters for 21 languages](#embedded)

[Compact](#compact) includes an embeddable library and a [module loader](verify-downloads.en.md#installer). Extract Embedded and open `LMX-Embedded/compact`. Run `./lmx install list` on Linux or macOS, or `.\lmx.exe install list` in Windows PowerShell. On Android, install the APK from the same folder. The Android windowed Commander uses the system package installer. Its terminal build requires a native shell.

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See `lmx.h`, `example.c`, `example.py` and `bindings/`. Run `check.exe` to test the library. Use `lmx.exe` for modules. Select Check in GDI or run `lmx check` in Win32 Console. To install Commander, first refresh the signed list using Update list online or `lmx install list --online --yes`. The embedded list predates these ZIPs.

On **FreeDOS**, `LMX.EXE` includes CWSDPMI. Run `LMX` to open the loader’s graphical or text menu. Use `LMX check` to verify the signature of the built-in catalog and `LMX install list` to list available modules.

To run [LMX Commander](commander.en.md), download the [full LMX build](index.html?lang=en#downloads). On Linux x86-64, Windows x64 and macOS you can also [install Commander from Compact](verify-downloads.en.md#commander-modules).

The same installer runs in the full build. It lists the C compilers and Python versions available for your system and installs your choice after you confirm. [Install GCC on Linux x86-64](verify-downloads.en.md#compiler).

**Lingvamyxa (LMX)** is a self-hosted (written in itself), homoiconic actor language for Live Programming, with a persistent runtime.

<a id="interpreter"></a>
The **live LMX interpreter** in [Commander](commander.en.md) runs programs without an external compiler. A running program can modify its own code, load new fragments and automatically save its current state directly in its source text.

```lmx
observer:
    int:
        last := 0, total := 0
    return: int
    events:
        value :int
        remember:
            last := value
        accumulate:
            total += value
        @:
            first := @remember
            second := @accumulate
        notify:
            first(value)
            second(value)
    demo:
        events\notify(3)
        events\notify(8)
        return: total
```

An LMX example of the [Observer](../docs/spec/patterns/05_observer_comparison.en.md) pattern. One handler remembers the last number, the other adds up all the numbers received. After events `3` and `8` the first holds `8` and the second `11`. The call `observer\demo()` returns `11`.

**Cross-platform support and bootstrapping.** LMX is implemented entirely in LMX. Porting it to a new platform requires only a compact, automatically generated [C99 snapshot of the kernel](https://github.com/michael0xf/LMX/tree/main/seed). Once compiled on the target system, the kernel bootstraps the rest of the environment.

**AI integration.** The LMX runtime provides a [text API](agents.en.md) for LLM agents and doubles as an MCP server. It indexes its own current state in a database so that agents can navigate the running program.

**Architecture and data model.** Code and data in LMX are isomorphic. Both use the same universal arrays. A stream of atoms forms LMX storage, with expressions represented as structures of operators and operands. Structurally, a program is a lexical forest of these arrays linked into a dynamic graph. Deterministic serialization of the lexical tree produces a clean `git diff` without reordering nodes.

**The actor model.** Independently executing parts of an LMX program (actors) communicate by exchanging [messages](operators/message.en.md#base-message-operations). This architecture scales uniformly from local actors addressed directly in memory to distributed actors addressed over a network.

**[World Wide Mix](operators/basic.en.md#wwm-api) (WWM).** In the WWM model there is just one document in the world. Any part of it, from an entire library to a book, a chapter or a single paragraph, can itself be treated as a document. Two adjacent paragraphs may reside on different computers, while people and programs can [work together](commander.en.md#wwm) on the very same paragraph.

**A unified syntax for all data.** With a minimal set of rules and markup symbols, the LMX grammar supports the description of hierarchical and tabular structures, as well as overlapping sets — which is particularly useful for complex text markup. As a result, LMX applications do not need external formats such as JSON, XML, or CSV: configurations, knowledge bases, and user data can all be described directly in the language itself.

## Analytical typing

Abstract types express common requirements for data, including primitive values. LMX has no catch-all types such as `any`. In a generic algorithm, the type is a parameter. In overload resolution, it is the key to selecting an implementation.

For example, the white level is `255` on an 8-bit scale and `1.0` on a normalized scale.

```lmx
light:
    case:
        int:
            return: int
            white:
                return: 255
        double:
            return: double
            white:
                return: 1.0
```

The expression `light\(choose(type(pixel)))\white()` returns `255` for `pixel :int` and `1.0` for `pixel :double`.

`satisfies` checks the used fields at every nesting level explicitly accessed by the receiving expression (`Consumer`) and primitive compatibility under the actor’s conversion table. A child actor inherits that table. `satisfies` then runs the specified `test`, the analytical check of behavior. The `satisfies` result is cached, including checks made during compilation.

## Two levels of abstraction and hybrid execution

The language combines two subsets:

- *Low-level* — for systems programming, direct memory access, resource management, and latency-critical tasks, at the level of C99.
- *High-level* — for rapid development of business logic, working with dynamic structures, metaprogramming, and orchestration, at the level of Python.

The same program can run in a **sandbox** under interpreter control or as compiled machine code (**native execution**). The [compilation section](LMX_semantics.en.md#explicit-compilation) explains when new code takes effect at a turn boundary.

LMX combines the expressiveness of dynamic languages with the rigor of systems languages.

## Comparing languages

The comparison uses **GoF** (Gang of Four), the classic collection of 23 design patterns: recurring solutions to software-design problems.

With explicit contracts, a type system, and pervasive low-level operations — such as taking an address (@) — the LMX implementations use 15% fewer non-whitespace characters in total than the Python implementations without optional type annotations (5,817 versus 6,870).

[Comparative examples of design pattern implementations in LMX](patterns.html?lang=en).

**Embedding LMX.** LMX provides gateways to [C99](LMX_semantics.en.md#c-boundary) and [Python](LMX_semantics.en.md#python-gateway). The same `py.*` gateway works with either an external or an embedded Python interpreter.

**Modularity through the C API.** The embedded LMX kernel can be linked to applications written in any language that supports the C ABI. The built-in installer can set up the full working environment when needed.

<a id="embedded"></a>
## LMX Embedded · adapters for 21 languages

[Download Compact for embedding](#compact) · [Verify the archive](verify-downloads.en.md#abi1) · [Library API](read.html?doc=c-api&lang=en)

Each kit includes the library, `lmx.h`, the Python package in `lmx/`, binding sources and examples in `bindings/`. Use a compiler or runtime for your system. JavaScript and TypeScript use Node.js, Kotlin uses the JVM and Dart uses native FFI.

Adapter availability varies by platform. The Windows NT x86 ZIP includes 19 adapters. Five were tested on NT 4.0 SP6a and all 19 in 32-bit processes on Windows 11. Free Pascal on NT 4.0 requires a compatible RTL. See `pascal/README.md`.

Every Windows NT x86 and FreeDOS ZIP includes two readable kernel trees. The working kernel is in `SRC/kernel/`. The verified bootstrap sources, recipe and Tool program are in `SRC/verified/`. See `SRC/FILES.TSV` for original paths and SHA-256. Compact includes the language adapters alongside the library.

Full also contains Commander, a native Tool in `TOOL/`, modules in `MODULES/` and the original sources and build scripts in `SOURCE.ZIP`. NT Full puts the loader and SDK in `abi/`. FreeDOS Full uses `COMPACT/` and `ABI/`. Run `REBUILD` from `LMX` with a separately installed GCC to rebuild the working kernel. Use MinGW GCC 4.7.2 on NT 4.0 and DJGPP GCC 9.3 on FreeDOS. These ZIPs do not bundle a C compiler or Python. The signed loader list does not yet offer them for either target.

In NT 4.0 Compact use `python24/` with CPython 2.4.4 x86. For FreeDOS use `ABI/MPY/` with MicroPython 1.24.1. Both adapters read and update integer fields in LMX documents. Supply the runtimes separately.

<a id="adapter-tests"></a>
- **Linux x86-64** · all tested except Free Pascal, Fortran · glibc library, loader also runs on musl
- **Windows x64** · all tested except Swift, Free Pascal, Fortran
- **macOS arm64** · all tested except Free Pascal, Fortran
- **macOS Intel** · all tested except Free Pascal, Fortran
- **Android 11+ arm64 / Android 11+ x86-64** · linked C, C++ · no device test
- **FreeDOS x86** · C, C++, MicroPython 1.24.1
- **Linux RISC-V 64 musl** · tested C, C++, Python, Ruby, Zig, PHP · under QEMU
- **Windows NT x86 · NT 4.0 SP6a** · C, C++, CPython 2.4.4, Free Pascal, Fortran
- **Windows 11 · WOW64 (x86)** · C, C++, Python, C#, JavaScript, TypeScript, Java, PowerShell, Go, PHP, Rust, Kotlin, LuaJIT, Ruby, VB.NET, Zig, Julia, Free Pascal, Fortran

<a id="adapters"></a>
### Using LMX in your application

- **C** · [lmx.h](c-api/lmx.h) · [Setup](read.html?doc=c-api&lang=en#availability) · [Example](c-api/message.c)
- **C++** · [lmx.hpp](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/lmx.hpp) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/check.cpp)
- **Python** · [lmx package](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/python/lmx/_api.py) · [Setup](read.html?doc=c-api&lang=en#python-client) · [Example](read.html?doc=c-api&lang=en#messages) · [NT 4.0](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/nt/python24/README.TXT) · [FreeDOS](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/dos/mpy/README.TXT)
- **C#** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/CSharp/Program.cs)
- **JavaScript · Node.js** · [index.js](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/index.js) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/test.js)
- **TypeScript · Node.js** · [index.d.ts](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/index.d.ts) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/test.ts)
- **Java** · [Lmx.java](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/src/lmx/Lmx.java) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/Example.java)
- **PowerShell** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Example.ps1)
- **Go** · [lmx.go](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/lmx.go) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/lmx_test.go)
- **PHP** · [Lmx.php](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/Lmx.php) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/test.php)
- **Rust** · [lib.rs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/src/lib.rs) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/src/lib.rs#L323)
- **Kotlin · JVM** · [Lmx.java](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/src/lmx/Lmx.java) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/Example.kt)
- **LuaJIT** · [lmx.lua](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/lmx.lua) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/test.lua)
- **Swift** · [LMX.swift](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/LMX.swift) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/main.swift)
- **Ruby** · [lmx.rb](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/lmx.rb) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/test.rb)
- **Dart · Flutter Native** · [lmx.dart](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/lib/lmx.dart) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/example/check.dart)
- **Visual Basic .NET** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/VisualBasic/Program.vb)
- **Zig** · [lmx.zig](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/lmx.zig) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/check.zig)
- **Julia** · [LMX.jl](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/LMX.jl) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/test.jl)
- **Free Pascal** · [lmx.pas](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/lmx.pas) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/checkpas.pas)
- **Fortran** · [lmx.f90](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/lmx.f90) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/example.f90)

<a id="compact"></a>**Compact builds** · [Adapters and test results](#embedded) · [SHA-256](verify-downloads.en.md#commander)

Compact includes the LMX ABI 1 library, headers, adapter sources and module loader. Both Windows NT x86 ZIPs share `lmx.dll`. Both FreeDOS ZIPs share `LIBLMX.A`. Pick the loader interface. On other platforms the Embedded links point to a shared kit for both interfaces.

- <a id="compact-window"></a>**Graphical builds**
    - [233-abi1-r5 · Linux x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · ABI 1
    - [233-abi1-r5 · Windows x64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · ABI 1
    - [233-abi1-r5 · macOS arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · ABI 1
    - [233-abi1-r5 · macOS Intel · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · ABI 1
    - [233-abi1-r5 · Android 11+ arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-abi1-r5 · Android 11+ x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-r24 · FreeDOS x86 · graphics VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r24-freedos-x86.zip) · LIBLMX.A · ABI 1
    - Linux RISC-V 64 musl · graphics — no window module
    - [233-r24 · Windows NT x86 · graphics GDI · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r24-windows-nt4-x86.zip) · lmx.dll · ABI 1 · XP SP3 and Windows 7 SP1 have not been tested in VMs
- <a id="compact-terminal"></a>**Terminal builds**
    - [233-abi1-r5 · Linux x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · ABI 1
    - [233-abi1-r5 · Windows x64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · ABI 1
    - [233-abi1-r5 · macOS arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · ABI 1
    - [233-abi1-r5 · macOS Intel · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · ABI 1
    - [233-abi1-r5 · Android 11+ arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · shared SDK, separate Terminal ZIP under Full
    - [233-abi1-r5 · Android 11+ x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · shared SDK, separate Terminal ZIP under Full
    - [233-r24 · FreeDOS x86 · terminal 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r24-freedos-x86.zip) · LIBLMX.A · ABI 1
    - [233-abi1-r5 · Linux RISC-V 64 musl · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-riscv64-musl.zip) · ABI 1
    - [233-r24 · Windows NT x86 · terminal Win32 Console · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r24-windows-nt4-x86.zip) · lmx.dll · ABI 1 · XP SP3 and Windows 7 SP1 have not been tested in VMs
    - MIR · c2m · Linux x86-64 · terminal — Compact prototype with native libraries · no Embedded
    - WASM · WASI · Node.js · terminal — no build · no Embedded

<a id="author"></a>[Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
