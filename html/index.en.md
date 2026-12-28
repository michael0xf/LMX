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
8. [LMX Math](read.html?doc=math&lang=en) — from a parabola to the Lorenz attractor. Change a parameter and see the plot update.
9. [LMX IDE](read.html?doc=ide&lang=en) (from version 230) — inspect a running program and change the values of its variables.
10. [Agent chat](read.html?doc=chat&lang=en) — ask about the document, selection or recording in the current pane.
11. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
12. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru) — a programming textbook in Russian.
13. <a id="downloads"></a>**Download LMX Commander** · [Signatures and checksums](verify-downloads.en.md)
    - Full graphical edition — [Linux x86-64 · 229-r2 · ZIP 17.64 MB](downloads/229-r2/LMX-Commander-Window-229-r2-linux-x86_64.zip) · 54.33 MB unpacked
    - Full graphical edition — [Windows x64 · 229-r2 · ZIP 16.14 MB](downloads/229-r2/LMX-Commander-Window-229-r2-windows-x64.zip) · 48.90 MB unpacked
    - [File manager](read.html?doc=commander&lang=en) · [Database navigator](read.html?doc=db-navigator&lang=en) · [Microservice builder](read.html?doc=microservice&lang=en) · [Notepad](read.html?doc=tools&lang=en#notes) · [Shared editing](read.html?doc=commander&lang=en#wwm)
    - [AI chat](read.html?doc=chat&lang=en) · [Local API](read.html?doc=agents&lang=en) · [MCP server over HTTP](read.html?doc=agents&lang=en#mcp) · [LMX interpreter](read.html?doc=language&lang=en#interpreter)
    - [LMX Paint](read.html?doc=paint&lang=en) · [SSH terminal](read.html?doc=ssh&lang=en) · [LMX Math](read.html?doc=math&lang=en) · [MP3 player](read.html?doc=tools&lang=en#player)
    - [Calculator](read.html?doc=tools&lang=en#calculator) · [ZIP archives](read.html?doc=tools&lang=en#archives) · [Processes](read.html?doc=tools&lang=en#processes) · [LMX Tools](read.html?doc=tools&lang=en#applications)
14. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
