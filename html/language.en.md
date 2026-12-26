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

**Lingvamyxa (LMX)** supports **Live Programming**. A running program can change its own code, for instance by adding another event handler. LMX itself is written in LMX (**self-hosting**).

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

The [Observer](../docs/spec/patterns/05_observer_comparison.en.md) pattern. Two methods receive the same event. `remember` keeps the last number and `accumulate` adds each number to a running total. After `3` and `8`, `last` is `8` and `total` is `11`. The call `observer\demo()` returns `11`.

The **runtime** can write the program's current state back into its source code (**serialization**). The next time you start the program, it can pick up where you left off (**persistence**).

**Porting LMX (bootstrapping).** Compile the [C99 snapshot of the kernel](https://github.com/michael0xf/LMX/tree/main/seed) on the new machine. The kernel sets up the rest of the environment.

**Working with agents.** LMX provides a [text API](agents.en.md) for agents based on large language models (**LLMs**) and a built-in **MCP** (Model Context Protocol) server. An index of the running program lets an agent find a method, its data and the places that call it.

## How data is represented

LMX stores code and data in the same universal arrays (**homoiconicity**). A name, number or operator is an atom. Atoms form expressions. Nested structures form trees (a **lexical forest**), and references link the trees into a dynamic graph.

Independent parts of an LMX program exchange [messages](operators/message.en.md#base-message-operations) (**actor model**). Each actor handles its mail in order, whether the sender is in the same address space or on another computer.

[**World Wide Mix**](operators/basic.en.md#wwm-api) (**WWM**) links Mix documents on different machines into a shared tree. Each editor has a separate cursor. While you edit chapter three, your coauthor inserts a chapter ahead of it. You're now in chapter four, with [your cursor in the same place](commander.en.md#wwm).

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
