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

**Lingvamyxa (LMX)** supports **Live Programming**, the practice of changing a program while it runs. For example, a program can load another event handler and subscribe it to the same events as its existing handlers. LMX is implemented in LMX itself, a property known as **self-hosting**.

In this example, two methods respond to the same event.

```lmx
observer:
    int: last := 0, total := 0
    return: int
    events:
        value :int
        @:
            first := @remember
            second := @accumulate
        remember:
            last := value
        accumulate:
            total += value
        notify:
            first(value)
            second(value)
    demo:
        events\notify(3)
        events\notify(8)
        return: total
```

The example above shows an [Observer](../docs/spec/patterns/05_observer_comparison.en.md), which reacts to events sent by another part of a program. Here, `remember` keeps the last event and `accumulate` adds each event to the total. After `3` and `8` the two values are `8` and `11`. The call `observer\demo()` returns `11`.

The **runtime** is the environment that executes a program and holds its working state. In LMX it supports **persistence**: the current state can be saved and later restored. Converting that state to a record for storage is called **serialization**; LMX can write it back into source files.

**Cross-platform support and bootstrapping.** Bootstrapping starts a system from a small initial package that prepares the rest of its environment. Porting LMX to a new platform uses a compact, automatically generated C99 snapshot of the core: it is compiled on the target system and then prepares the remaining environment itself.

**Working with agents.** The LMX runtime provides a [text API](agents.en.md) for agents based on an **LLM** (large language model). It also acts as an **MCP** (Model Context Protocol) server: through this protocol a client accesses a program's data and tools. The current state is indexed in a database so models can find the relevant parts of a program.

## How data is represented

**Homoiconicity** means that a program is represented by the same structures it manipulates as data. LMX code and data use the same universal arrays. A stream of atoms, indivisible units of notation such as names and numbers, forms LMX storage; expressions belong to it as structures of operations and operands. Nested structures form a **lexical forest**, a collection of trees, and references between them connect the program into a dynamic graph.

The **actor model** describes independently executing parts of a program communicating through messages. Each actor receives messages and handles them in sequence. This architecture scales from local actors with direct memory addressing to interactions between machines with network addressing.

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
