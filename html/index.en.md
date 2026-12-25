# Project documents LMX

**Lingvamyxa (LMX)** is a [data storage format](read.html?doc=grammar&lang=en#structure), a [programming language](read.html?doc=language&lang=en) and an environment for developing and running applications. You can write a script, run it in the interpreter and [compile](read.html?doc=semantics&lang=en#explicit-compilation) selected parts of the program to machine code.

**Live Programming** means changing a program while it runs. In [LMX Commander](read.html?doc=commander&lang=en), for instance, you can add a column that displays database records alongside file names, then give those records a pane of their own. You can use the built-in applications as they stand, extend them or write your own from scratch.

The LMX kernel was designed for developers working with [agents](read.html?doc=agents&lang=en). A running application describes its own interface. An agent can find a method, inspect its dependencies, propose a change and check the result against the same data. Authorized changes can take effect [without stopping the application](read.html?doc=semantics&lang=en#edit-api-runtime-server).

A single function of an application can become a [microservice](read.html?doc=microservice&lang=en) with its own address and database. Several services can edit a [shared Mix document](operators/basic.en.md#wwm-api). For example, an order service adds a line to a dispatch note, the warehouse records the shipment and the dispatcher sees both entries in Commander. Each participant has its own cursor in the document.

You can embed the compact kernel in a program written in any language that can call a C interface in a shared library (`.dll`, `.so` or `.dylib`). LMX programs can call external code through the [C99](read.html?doc=semantics&lang=en#c-boundary) and [Python](read.html?doc=semantics&lang=en#python-gateway) gateways. The installer for embedded Python places the interpreter in the application directory.

The [bootstrap kit](https://github.com/michael0xf/LMX/tree/main/seed) provides a starting point for ports to platforms with a C99 compiler. The project has tested builds on Linux x86-64, macOS on Apple Silicon and Windows x86-64. The [platform plan](https://github.com/michael0xf/LMX/blob/main/lmx-dev/C99.md) also covers Linux arm64, macOS x86-64, Linux on RISC-V, WebAssembly (WASI), MIR and Android (arm64 and x86-64).

<a id="project-documents"></a>**Contents**

1. [The LMX language](read.html?doc=language&lang=en) — how data is represented and how programs run.
2. [LMX Commander](read.html?doc=commander&lang=en) — a two-pane file manager whose workspace is itself an LMX document.
3. [API for agents](read.html?doc=agents&lang=en) — connect an agent to an application and request a change.
4. [Building a microservice](read.html?doc=microservice&lang=en) — from an order structure to a running HTTP service backed by a database.
5. [Comparative examples of design pattern implementations in LMX](patterns.html?lang=en)
6. [Grammar](read.html?doc=grammar&lang=en) — how to write data, expressions and Mix markup.
7. [Semantics](read.html?doc=semantics&lang=en) — values, types, calls and execution.
8. [Semantics through examples](read.html?doc=guide&lang=en) — from declarations to changes in a running program.
9. [Types and implementations](read.html?doc=operators%2Ftypes.en.md&lang=en) — primitive types and their implementation code.
10. [Source code examples](examples.html?lang=en) — calls, binding, arrays, expressions and failure handling.
11. [Language operators](operators.html?lang=en) — basic operators and a reference organized by group.
12. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
13. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru) — a programming textbook in Russian.
14. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
15. [Project repository](https://github.com/michael0xf/LMX)
