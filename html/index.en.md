# Project documents LMX

**Lingvamyxa (LMX)** is a [data storage format](read.html?doc=grammar&lang=en#structure), a [programming language](read.html?doc=language&lang=en) and an environment for developing and running applications. You can write a script, run it in the interpreter and [compile](read.html?doc=semantics&lang=en#explicit-compilation) selected parts of the program to machine code.

Browsing a folder of drawings? You might like to see the price of each part alongside its drawing. Add a column in [LMX Commander](read.html?doc=commander&lang=en) that reads prices from your database. You can change the program [while it runs](read.html?doc=semantics&lang=en#edit-api-runtime-server) (**Live Programming**).

You can ask an [agent](read.html?doc=agents&lang=en) to do the job. With your permission, it can inspect the entire application, including the source code, the data and the connections between them. It can find the method, change it and try it out on the same data. Encrypted user data stays private without the key.

Any part of the application can run as a [microservice](read.html?doc=microservice&lang=en) with its own address and database.

[**World Wide Mix**](read.html?doc=commander&lang=en#wwm) (**WWM**) joins documents on different computers into a single tree. People and programs can edit the same branch together.

You change the title of a book. Your coauthor then fixes a typo in the first chapter. Now you've changed your mind. Press **Ctrl+Z**. The old title comes back. The typo doesn't.

[WWM](operators/basic.en.md#wwm-api) works independently of how messages travel. Send them over a network, carry them on a flash drive or, if you prefer, entrust the flash drive to a carrier pigeon.

You can embed the LMX kernel in any program that can call C functions in a shared library. LMX itself can call [C99](read.html?doc=semantics&lang=en#c-boundary) and [Python](read.html?doc=semantics&lang=en#python-gateway). To port LMX to another platform, take a C99 compiler and the [bootstrap kit](https://github.com/michael0xf/LMX/tree/main/seed).

<a id="project-documents"></a>**Contents**

1. [The LMX language](read.html?doc=language&lang=en) — how data is represented and how programs run.
2. [LMX Commander](read.html?doc=commander&lang=en) — a two-pane file manager whose workspace is itself an LMX document.
3. [API for agents](read.html?doc=agents&lang=en) — connect an agent to an application and request a change.
4. [Building a microservice](read.html?doc=microservice&lang=en) — from an order structure to a running HTTP service backed by a database.
5. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
6. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru) — a programming textbook in Russian.
7. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
