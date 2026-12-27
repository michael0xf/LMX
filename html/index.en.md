# Project documents LMX

**Lingvamyxa (LMX)** is a [data storage format](read.html?doc=grammar&lang=en#one-notation-for-data-and-marks), a [programming language](read.html?doc=language&lang=en) and an environment for developing and running applications. A table, its column definitions and the program that processes it all share the same notation and can form part of a single document.

**Programs as data.** An LMX program can use the language itself to modify both the contents of the table and its own code as it runs (Live Programming). The same code can run in the interpreter or be compiled to machine code.

**Applications within documents.** The workspace of the two-pane file manager [LMX Commander](read.html?doc=commander&lang=en) is itself a Mix document. Either pane can therefore display a document containing [another Commander workspace](read.html?doc=commander&lang=en#document) between two paragraphs of text, complete with both panes and its own terminal.

For example, in a folder of drawings it helps to see the price of each part alongside its drawing. Add a column in LMX Commander that shows prices from your database.

**AI integration.** With the owner's permission, an [LLM agent](read.html?doc=agents&lang=en) has access to the entire running application except for encrypted user data. The agent can follow links between program elements to locate a method, modify it and test the result on the same data.

**Distributed applications.** Since parts of a program communicate by exchanging messages, they can also run as independent [microservices](read.html?doc=microservice&lang=en), each with its own address and database.

**World Wide Mix (WWM).** Mix documents form a common tree whose branches can reside on different computers. People and programs can work on the same branch simultaneously. A document has a shared revision history, yet each author has a different [“last edit”](read.html?doc=commander&lang=en#wwm). An author can undo that edit while preserving subsequent changes by others.

[WWM](operators/basic.en.md#wwm-api) is independent of the transport. In principle, even a carrier pigeon with a flash drive could deliver the messages.

<a id="project-documents"></a>**Contents**

1. [The LMX language](read.html?doc=language&lang=en) — how data is represented and how programs run.
2. [LMX Commander](read.html?doc=commander&lang=en) — a two-pane file manager whose workspace is itself an LMX document.
3. [API for agents](read.html?doc=agents&lang=en) — connect an agent to an application and request a change.
4. [Building a microservice](read.html?doc=microservice&lang=en) — from an order structure to a running HTTP service backed by a database.
5. [LMX Tools](read.html?doc=tools&lang=en) — touch up a picture under a magnifying glass, play a recording or look inside an archive.
6. [Database navigator](read.html?doc=db-navigator&lang=en) — compare a MySQL table with a MongoDB collection side by side.
7. [SSH terminal](read.html?doc=ssh&lang=en) — use a remote shell and full-screen programs.
8. [LMX IDE](read.html?doc=ide&lang=en) — inspect a running program and change the values of its variables.
9. [LMX Math](read.html?doc=math&lang=en) — from a parabola to the Lorenz attractor. Change the parameters or the program itself.
10. [Agent chat](read.html?doc=chat&lang=en) — ask about the document, selection or recording in the current pane.
11. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
12. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru) — a programming textbook in Russian.
13. <a id="downloads"></a>**Download LMX 226-r2** · [Signatures and checksums](verify-downloads.en.md)
    - Commander, window and terminal — [Linux x86-64 · ZIP 17.10 MB](downloads/226-r2/LMX-Commander-Window-226-r2-linux-x86_64.zip) · 52.28 MB unpacked
    - Commander, terminal — [Linux x86-64 · ZIP 10.30 MB](downloads/226-r2/LMX-Commander-226-r2-linux-x86_64.zip) · 32.06 MB unpacked
    - Commander, terminal — [Linux ARM64 · ZIP 10.48 MB](downloads/226-r2/LMX-Commander-226-r2-linux-arm64-gnu.zip) · 32.88 MB unpacked
    - Terminal MP3 player — [Linux x86-64 · ZIP 0.84 MB](downloads/226-r2/LMX-Player-226-r2-linux-x86_64.zip) · 1.99 MB unpacked
    - [Release 226 archive for Windows x64 and Linux](verify-downloads-226.en.md) · SQLite-only Commander
14. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
