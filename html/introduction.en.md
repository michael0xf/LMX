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

In the [Observer example](../docs/spec/patterns/05_observer_comparison.en.md), `remember` keeps the last event and `accumulate` adds each event to the total. After `3` and `8` the two values are `8` and `11`. The call `observer\demo()` returns `11`.

**Lingvamyxa (LMX)** is a self-hosted (written in itself), homoiconic actor language for Live Programming, with a persistent runtime. A program modifies itself while running using the language's own facilities — including loading new code fragments on the fly — and can automatically save (serialize) its current state back into source files.

**Cross-platform support and bootstrapping.** LMX is implemented entirely in LMX. Porting it to a new platform requires only a compact, automatically generated C99 snapshot of the core: it is compiled on the target system and then bootstraps the rest of the environment itself.

**Built-in AI integration.** The LMX runtime provides a full-featured textual API for LLM agents and also acts as an MCP server compatible with the Model Context Protocol developed by Anthropic. It indexes its current state in a database to help models navigate it.

**Architecture and data model.** Code and data in LMX are isomorphic: both use the same universal arrays. An atom stream forms LMX storage; expressions belong to it as structures of operations and operands. Structurally, a program is a lexical forest of these arrays connected into a dynamic graph. This architecture scales uniformly from local actors, with direct physical addressing in memory, to distributed interactions between machines, with compound network addressing.

**A unified syntax for all data.** With a minimal set of rules and markup symbols, the LMX grammar supports the description of hierarchical and tabular structures, as well as overlapping sets — which is particularly useful for complex text markup. As a result, LMX applications do not need external formats such as JSON, XML, or CSV: configurations, knowledge bases, and user data can all be described directly in the language itself.

**Analytical typing.** Abstract types express common requirements for data, including primitive values. LMX has no catch-all types such as `any`. In a generic algorithm, the type is a parameter. In overload resolution, it is the key to selecting an implementation.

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

**Two levels of abstraction and hybrid execution.** The language combines two subsets:

- *Low-level* — for systems programming, direct memory access, resource management, and latency-critical tasks, at the level of C99.
- *High-level* — for rapid development of business logic, working with dynamic structures, metaprogramming, and orchestration, at the level of Python.

The runtime can switch on the fly between two execution modes for the same code: a **safe sandbox** (strictly controlled interpretation) and **native mode** (maximally optimized execution of compiled machine code).

Unlike traditional languages, where brevity comes at the cost of control, LMX combines the expressiveness of dynamic languages with the rigor of systems languages. With explicit contracts, a type system, and pervasive low-level operations — such as taking an address (@) — the LMX implementations of the 23 basic GoF patterns use 15% fewer non-whitespace characters in total than the Python implementations without optional type annotations (5,817 versus 6,870).

1. [Comparative examples of design pattern implementations in LMX](patterns.html?lang=en)
2. [Grammar](read.html?doc=grammar&lang=en) — how to write data, expressions and Mix markup.
3. [Semantics](read.html?doc=semantics&lang=en) — values, types, calls and execution.
4. [Semantics through examples](read.html?doc=guide&lang=en) — from declarations to changes in a running program.
5. [Types and implementations](read.html?doc=operators%2Ftypes.en.md&lang=en) — primitive types and their implementation code.
6. [Source code examples](examples.html?lang=en) — calls, binding, arrays, expressions and failure handling.
7. [Language operators](operators.html?lang=en) — basic operators and a reference organized by group.
8. [Project repository](https://github.com/michael0xf/LMX)
9. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
10. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
