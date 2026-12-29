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

[Embeddable library API](read.html?doc=c-api&lang=en)

## How much space does LMX take?

**LMX-Embedded 229-abi1-preview1 · ABI 1**

| Platform | ZIP archive | Unpacked | Library alone |
| --- | --- | --- | --- |
| Linux x86-64 | 3.01 MB | 10.47 MB | `liblmx.so` · 10.36 MB |
| Windows x64 | 3.05 MB | 10.44 MB | `lmx.dll` · 10.30 MB |
| macOS · Intel | 3.24 MB | 11.40 MB | `liblmx.dylib` · 11.29 MB |

The kit also includes headers, examples, the Python package, a verification program and licenses.

- [LMX Commander 229-r3 for Linux x86-64](verify-downloads.en.md#commander) · ZIP 18.15 MB · 55.78 MB unpacked
- [LMX Commander 229-r3 for Windows x64](verify-downloads.en.md#commander) · ZIP 16.53 MB · 50.10 MB unpacked

The full Commander package includes graphical and terminal modes, built-in applications and database drivers. Compilers and Python are installed separately. On Linux, the window uses the system FreeType, HarfBuzz and Fontconfig libraries. To build programs, [install the LMX translator and C compiler together](verify-downloads.en.md#compiler).

Use `nographics` to build a terminal-only version of LMX. It can run on a server without a graphical desktop.

## Download the compact LMX kernel

LMX-Embedded includes the LMX kernel, the module installer and [libcurl](operators/net.en.md). Use the [embedded library API](c-api.en.md) to send messages to LMX actors, receive replies and work directly with documents and tables.

[Linux x86-64 · ZIP 3.01 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-linux-x86_64.zip) · [Windows x64 · ZIP 3.05 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-windows-x64.zip) · [macOS · Intel · ZIP 3.24 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-macos-x86_64.zip) · [Signatures and checksums](verify-downloads.en.md#abi1)

### Loader from release 226-r2

The archive includes a single library with the module loader API, a header, a verification example and licenses.

[Linux x86-64 · ZIP 2.39 MB](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip) · 8.93 MB unpacked · [Signatures and checksums](verify-downloads.en.md)
