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

In `demo`, two **observers** receive the numbers 3 and 8. The first remembers the latest number, while the second adds each number to a running total. Thus, after `notify(8)`, `last` holds 8 and `demo` returns 11.

Each observer is a method: a part of the program that defines an action. `first` and `second` hold references to `remember` and `accumulate`. Method `notify` passes them a number, while these references select the response. Replacing a reference changes how the next number is handled.

In **Lingvamyxa (LMX)**, data and code share one structural notation. Here, `observer` groups numbers, references and method bodies. Such Structures make up the program. It can read and explicitly edit its graph, then save the changed graph as source text.

## From one structure to a program

References let a program connect existing parts. To connect them, it must check whether the data suits the selected method. `satisfies` checks the fields the method accesses and the permitted conversions of their values. An additional `test` can check behaviour. The method therefore states requirements for the part of the structure it uses.

Parts that need to work independently can be organized as **actors**. Each actor has its own data and handles received messages one at a time. Different actors can work in parallel, even on different machines. References connect structures within the program; messages let independent participants exchange data and requests.

## How the program runs

- At **L3**, operations check their requirements on data. This makes it convenient to combine methods into an application.
- At **L2**, code can access memory directly and call C functions. This is where libraries connect to LMX.

Both levels share the same structural foundation. A method can be interpreted by executing its graph record or compiled to machine code. Each call uses an applicable machine implementation when available; otherwise the interpreter executes the body.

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
