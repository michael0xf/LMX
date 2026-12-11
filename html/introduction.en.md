```lmx
observer:
    int: value
    int: last 0
    int: total 0
    @: first @remember
    @: second @accumulate
    return: int
    remember:
        node\last := value
    accumulate:
        node\total += value
    notify:
        first(value)
        second(value)
    demo:
        node\last := 0
        node\total := 0
        notify(3)
        notify(8)
        return: node\total
```

In `demo` two **observers** receive the numbers 3 and 8. The first remembers the latest number. The second adds each number to a running total. After `notify(8)`, `last` holds 8 and `demo` returns 11.

Why can `notify` work without knowing what to do with a number? The fields `first` and `second` hold references to `remember` and `accumulate`. Replacing a reference changes the response to the next number while keeping the notification mechanism intact.

In **Lingvamyxa (LMX)** data and code have the same structure. One record can hold a number, a reference to a method and the method itself. These records make up the program. While running, it can inspect and change its parts and save its new state as source text.

## From one structure to a program

References connect structures into a graph. Each independent participant in a program, called an **actor**, has its own data. It handles messages one at a time. Different actors can work in parallel, even on different machines.

How can a method tell whether it can use the data? `satisfies` checks the fields the method accesses and the permitted conversions of their values. A `test` can check behaviour as well. The method can therefore state requirements for just the part of the structure it uses.

## How the program runs

- At **L3**, operations check their requirements on data. This makes it convenient to combine methods into an application.
- At **L2**, code can access memory directly and call C functions. This is where libraries connect to LMX.

The same method can be interpreted or compiled to machine code. LMX is designed to express its own core. A compact C99 version of the core provides the starting point on a new platform.

**Where to go next**. To trace a call such as `notify(3)` through to its result, start with Semantics through examples. To compare solutions to the same problem across languages, open the design patterns. The example at the top of this page is called Observer.

1. [Comparative examples of design pattern implementations in LMX](patterns.html?lang=en)
2. [Grammar](read.html?doc=grammar&lang=en) — how to write data, expressions and Mix markup.
3. [Semantics](read.html?doc=semantics&lang=en) — values, types, calls and execution.
4. [Semantics through examples](read.html?doc=guide&lang=en) — from declarations to changes in a running program.
5. [Types and implementations](read.html?doc=operators%2Ftypes.en.md&lang=en) — primitive types and their implementation code.
6. [Source code examples](examples.html?lang=en) — calls, binding, arrays, expressions and failure handling.
7. [Language operators](operators.html?lang=en) — basic operators and a reference organized by group.
8. [Project repository](https://github.com/michael0xf/LMX)
9. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
