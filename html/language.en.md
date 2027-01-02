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

[Compact](#compact) and Full are two starting configurations of LMX. Both include the kernel, its graph, the [module loader](verify-downloads.en.md#installer) and the translator. Compact starts with a small set of modules. Full is a fully populated Compact, including the LMX Commander shell.

Open `LMX` in a desktop Compact archive or `LMX-Embedded` in the SDK. Refresh the signed module catalogue with `./lmx-cli install list --online --yes` on Linux x86-64 or macOS. On Windows x64, use `.\lmx-cli.exe install list --online --yes` in PowerShell. [Android and RISC-V commands](verify-downloads.en.md#abi1).

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See the [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api) for headers and examples. Run `check.exe` to test the library. Use `lmx.exe` for modules. Select Check in GDI or run `lmx check` in Win32 Console. To install Commander, first refresh the signed list using Update list online or `lmx install list --online --yes`. The embedded list predates these ZIPs.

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

<a id="modules"></a>**Modularity.** You can embed the LMX kernel in an application written in any language that can call C functions. The functions that give your application access to the kernel make up the [C API](read.html?doc=c-api&lang=en). Through this interface your application can ask the [built-in installer](read.html?doc=c-api&lang=en#lmx_loader_apply) for a list of available components. It marks the ones you already have. At your request, the installer can install or remove any components you select, one at a time or in groups.

## What does it take to print one label?

The mailroom has a program that reads department numbers and names from a [spreadsheet](operators/document-sheet.en.md) and prints labels for envelopes. A person sorting the mail can read the department name. How will a sorting machine know where to send the envelope?

Let’s print the department number as a [barcode](reading/barcodes.en.md#reading-content) next to the name. Our program already knows how to read the spreadsheet and print labels. All we need from LMX is a way to [turn a number into an image](operators/image-barcode.en.md#purpose-encoding).

We select the LMX barcode module in the [catalogue](read.html?doc=c-api&lang=en#catalog). The C library `libdmtx` draws the image. We can leave the choice of library to the installer because the catalogue lists each module’s **dependencies**, the libraries and other modules it needs to work.

The [installer](read.html?doc=c-api&lang=en#network) checks what’s already on the computer and tells us how much it needs to download. One command downloads, verifies and installs the module along with any missing dependencies. Now we can disconnect from the network and print the whole batch. [Calling a function](read.html?doc=c-api&lang=en#methods) never triggers a download.

Suppose tomorrow we get access to a [MySQL database](operators/db-mysql.en.md) instead of a spreadsheet. We add the MySQL module and change the part of the program that reads the department list. The code that prints the labels stays the same.

If we go back to the spreadsheet, we can remove the MySQL module. The installer also removes the libraries it added solely for that module. It keeps anything we explicitly selected and anything another module still needs.

## From Compact to Full and back

For the mailroom, we can start with [Compact](#compact) and add the barcode module. Compact contains the LMX kernel, [adapters](#embedded) for other languages and a loader that uses the `libcurl` library to download files.

Install every module and application and you get exactly the contents of [Full](index.html?lang=en#downloads) for the same release. That includes [LMX Commander](commander.en.md), a shell where you can manage files, write programs and run them.

You can also start with Full. Remove the extra components one by one and you end up with the same files you would get by unpacking Compact. Your own programs, documents and settings stay intact.

How can we install one library on its own? Each of the [198 C libraries](read.html?doc=c-api&lang=en#catalog) in Full comes in a separate file. The program loads the ones it needs at run time. These are called **dynamic libraries**. We can print our first barcode without installing a C compiler or rebuilding the program.

If you’re building a program and want to include a library’s code in the executable itself, you need a **static copy** of that library. Once you’ve [installed a compiler](verify-downloads.en.md#installer), you can use the loader to download static copies of any of the libraries you’ve installed.

<a id="embedded"></a>
## LMX Embedded · adapters for 21 languages

We chose a barcode module without ever asking what language the mailroom program was written in. Now let’s see how the program passes data to LMX and gets a result back.

The header file [`lmx.h`](c-api/lmx.h) declares the functions that give the program access to the LMX kernel. For example, to read a document containing department names, [`lmx_read`](read.html?doc=c-api&lang=en#lmx_read) needs the address of the text in memory and its length in bytes. The Russian word for Sales, “Сбыт”, has four letters but takes eight bytes in UTF-8.

The rules for passing arguments and returning results at the machine code level form the [application binary interface (ABI)](read.html?doc=c-api&lang=en#availability). Each language has its own **adapter**. You supply the text as you normally would in that language. The adapter prepares it for the C function.

To embed LMX, download the [software development kit (SDK)](#compact-sdk) for the operating system and processor your program will run on. The kit includes the LMX library, `lmx.h`, the adapters and [examples](#adapters).

### Where the adapters were tested

The [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api) contains the source code for all the adapters. The table shows which examples ran on each system. It also identifies cases where the check covered only linking the program with the library.

<a id="adapter-tests"></a>

| System and processor | Languages tested |
| --- | --- |
| Linux x86-64 | All 21 · glibc library and clients |
| Linux RISC-V 64 musl | C · under QEMU |
| Windows x64 | 18 of 21 · all except Swift, Free Pascal, Fortran |
| Windows NT 4.0 SP6a · x86 | C, C++, CPython 2.4.4, Free Pascal, Fortran |
| Windows 11 · 32-bit application | 19 of 21 · all except Swift, Dart |
| macOS arm64 | 19 of 21 · all except Free Pascal, Fortran |
| macOS Intel | 19 of 21 · all except Free Pascal, Fortran |
| Android 11+ arm64 / Android 11+ x86-64 | Linking only · C, C++ · app run on the Android x86-64 emulator, clients for both processors in QEMU |
| FreeDOS x86 | C, C++, MicroPython 1.24.1 |

<a id="adapters"></a>
### Using LMX in your application

Find the language your program is written in. Each entry links to the adapter source code, setup instructions and a sample program.

- **C** · [lmx.h](c-api/lmx.h) · [Setup](read.html?doc=c-api&lang=en#availability) · [Example](c-api/message.c)
- **C++** · [lmx.hpp](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/lmx.hpp) · [Setup](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/README.md) · [Example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/check.cpp)
- **Python** · [lmx adapter](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/python/lmx/_api.py) · [Setup](read.html?doc=c-api&lang=en#python-client) · [Example](read.html?doc=c-api&lang=en#messages) · [NT 4.0](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/nt/python24/README.TXT) · [FreeDOS](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/dos/mpy/README.TXT)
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

<a id="compact"></a>
## Which build should I download?

To choose your own components, download Compact [with a window](#compact-window) or [for the terminal](#compact-terminal). Both use the same LMX library. To [embed LMX in your application](#embedded), choose the [SDK](#compact-sdk). To start with a complete working environment including Commander, choose [Full](index.html?lang=en#downloads).

Find your operating system and processor in the appropriate list. Each link shows the download size and the size of the unpacked files. You can review the [test results](#adapter-tests) before downloading and [check the SHA-256 checksum](verify-downloads.en.md#commander) afterwards to make sure the file arrived intact.

<a id="compact-files"></a>

- <a id="compact-window"></a>**Graphical builds**
    - [233-r34 · Linux x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-linux-x86_64.zip) (11.25 MB download, 46.00 MB unpacked)
    - [233-r34 · Linux RISC-V 64 musl · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-linux-riscv64-musl.zip) (11.77 MB download, 45.61 MB unpacked)
    - [233-r34 · Windows x64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-windows-x64.zip) (11.15 MB download, 46.16 MB unpacked)
    - [233-r34 · Windows NT x86 · graphics GDI · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-windows-nt4-x86.zip) (11.71 MB download, 40.88 MB unpacked)
    - [233-r34 · macOS arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-macos-arm64.zip) (11.52 MB download, 47.55 MB unpacked)
    - [233-r34 · macOS Intel · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-macos-x86_64.zip) (11.46 MB download, 47.40 MB unpacked)
    - [233-r34 · Android 11+ arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-android.apk) (19.92 MB download, 78.67 MB unpacked)
    - [233-r34 · Android 11+ x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-android.apk) (19.92 MB download, 78.67 MB unpacked)
    - [233-r34 · FreeDOS x86 · graphics VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-freedos-x86.zip) (15.46 MB download, 52.09 MB unpacked)
- <a id="compact-terminal"></a>**Terminal builds**
    - [233-r34 · Linux x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-linux-x86_64.zip) (11.25 MB download, 46.00 MB unpacked)
    - [233-r34 · Linux RISC-V 64 musl · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-linux-riscv64-musl.zip) (11.77 MB download, 45.61 MB unpacked)
    - [233-r34 · Windows x64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-windows-x64.zip) (11.14 MB download, 46.14 MB unpacked)
    - [233-r34 · Windows NT x86 · terminal Win32 Console · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-windows-nt4-x86.zip) (11.71 MB download, 40.87 MB unpacked)
    - [233-r34 · macOS arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-macos-arm64.zip) (11.52 MB download, 47.55 MB unpacked)
    - [233-r34 · macOS Intel · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-macos-x86_64.zip) (11.46 MB download, 47.40 MB unpacked)
    - [233-r34 · Android 11+ arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-android-arm64.zip) (11.49 MB download, 47.02 MB unpacked) · requires a shell
    - [233-r34 · Android 11+ x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-android-x86_64.zip) (11.62 MB download, 46.79 MB unpacked) · requires a shell
    - [233-r34 · FreeDOS x86 · terminal 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-freedos-x86.zip) (15.45 MB download, 52.09 MB unpacked)

<a id="compact-sdk"></a>**SDKs for embedding**

- [233-abi1-r34 · Linux x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-linux-x86_64.zip) (7.96 MB download, 34.19 MB unpacked)
- [233-abi1-r34 · Linux RISC-V 64 musl](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-linux-riscv64-musl.zip) (7.77 MB download, 33.37 MB unpacked)
- [233-abi1-r34 · Windows x64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-windows-x64.zip) (8.00 MB download, 34.73 MB unpacked)
- [233-abi1-r34 · macOS arm64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-macos-arm64.zip) (8.06 MB download, 34.70 MB unpacked)
- [233-abi1-r34 · macOS Intel](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-macos-x86_64.zip) (8.01 MB download, 34.61 MB unpacked)
- [233-abi1-r34 · Android 11+ arm64 / Android 11+ x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r34-android.zip) (32.09 MB download, 72.58 MB unpacked)

<a id="choice"></a>
## Who gets to change the program?

Back in the mailroom, one department now occupies a whole floor. Who will add the room number to the label? Perhaps the person who sorts the mail every day. On that same computer they can [install Commander](verify-downloads.en.md#commander-modules), open the source code, make the change and print a test sheet. Whether to keep the development tools on that computer is up to them.

<a id="access"></a>Industrial equipment running Windows 3.11 is still being serviced today. For millions of students, having a hundred dollars in their pocket is about as rare as a birthday. All these people should be able to write and improve software without expensive subscriptions or the latest hardware, safeguarding their world against the accidental breakdown of advanced technologies.

<a id="author"></a>[Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
