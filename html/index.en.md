# Project documents LMX

**Lingvamyxa (LMX)** is a [data storage format](read.html?doc=grammar&lang=en#graph-records-and-execution), a [programming language](read.html?doc=language&lang=en) and an environment for developing and running applications. A table, its column definitions and the program that processes it all share the same notation and can form part of a single document.

**Programs as data.** An LMX program can use the language itself to modify both the contents of the table and its own code as it runs (Live Programming). The same code can run in the interpreter or be compiled to machine code.

**Applications within documents.** The workspace of the two-pane file manager [LMX Commander](read.html?doc=commander&lang=en) is itself a Mix document. Either pane can therefore display a document containing [another Commander workspace](read.html?doc=commander&lang=en#document) between two paragraphs of text, complete with both panes and its own terminal.

For example, in a folder of drawings it helps to see the price of each part alongside its drawing. Add a column in LMX Commander that shows prices from your database.

**AI integration.** With the owner's permission, an [LLM agent](read.html?doc=agents&lang=en) has access to the entire running application except for encrypted user data. The agent can follow links between program elements to locate a method, modify it and test the result on the same data.

**Distributed applications.** Since parts of a program communicate by exchanging messages, they can also run as independent [microservices](read.html?doc=microservice&lang=en), each with its own address and database.

**World Wide Mix (WWM).** Mix documents form a common tree whose branches can reside on different computers. People and programs can work on the same branch simultaneously. A document has a shared revision history, yet each author has a different [“last edit”](read.html?doc=commander&lang=en#wwm). An author can undo that edit while preserving subsequent changes by others.

[WWM](operators/basic.en.md#wwm-api) is independent of the transport. In principle, even a carrier pigeon with a flash drive could deliver the messages.

<a id="project-documents"></a>**Contents**

1. [The LMX language](read.html?doc=language&lang=en) — how data is represented and how programs run. The live [LMX interpreter](read.html?doc=language&lang=en#interpreter) runs programs without an external compiler. A running program can modify its own code and save its state directly in its source text.
2. [LMX Commander](read.html?doc=commander&lang=en) — a standalone two-pane file manager with a [distinctive way to select files](read.html?doc=commander&lang=en#selection) across directories. Select an entire project, exclude the build directory, then add back just the latest build log. In a window or a terminal, the same **F5** key copies a directory tree to [another computer](read.html?doc=commander&lang=en#remote) or a single cell from MySQL to MongoDB.
3. [API for agents](read.html?doc=agents&lang=en) — a [local API](read.html?doc=commander&lang=en#agents) and an [MCP server over HTTP](read.html?doc=agents&lang=en#mcp). The application tells an agent what it can do, what data to send and how to check the result.
4. [Building a microservice](read.html?doc=microservice&lang=en). The [microservice builder](read.html?doc=microservice&lang=en#service) turns a single `service.lmx` file into the source code for a service, including database queries and HTTP handlers.
5. [LMX Tools](read.html?doc=tools&lang=en) — Commander’s built-in applications. Edit a picture under a magnifier, start a playlist, open a shared document or look inside an archive.
6. [Database navigator](read.html?doc=db-navigator&lang=en) — [move selected cells or entire rows](read.html?doc=db-navigator&lang=en#records) from one database to another with a single press of **F6**. Open SQLite, MySQL, PostgreSQL or MongoDB in either pane. Commander matches columns by name even if their order differs.
7. [Cross-platform, self-contained SSH terminal](read.html?doc=ssh&lang=en) — start a program on another computer, return to your files and switch back to the [running session](read.html?doc=ssh&lang=en#sessions) at any time.
8. [LMX Math](read.html?doc=math&lang=en) — change parameters and watch the plot update. Set the angle between successive seeds in the [sunflower model](read.html?doc=math&lang=en#sunflower) to 135° and the spirals turn into eight rays. [Ideas for your own programs](read.html?doc=math&lang=en#experiments) range from plotting a signal’s spectrum to tracing a satellite’s orbit.
9. [LMX IDE](read.html?doc=ide&lang=en) — check the source, [run a draft](read.html?doc=ide&lang=en#values) and return to the snapshot you ran.
10. [Agent chat](read.html?doc=chat&lang=en). Ask the agent to compare two panes, locate a file and [propose a copy](read.html?doc=chat&lang=en#proposals). You confirm the operation.
11. [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.
12. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru) — a programming textbook in Russian.
13. <a id="downloads"></a>**Download LMX · full builds** · [Verify downloads](verify-downloads.en.md#commander)
    - [233-r17 · Linux x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-linux-x86_64.zip)
    - [233-r17 · Linux x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-linux-x86_64.zip)
    - [233-r17 · Windows x64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-windows-x64.zip)
    - [233-r17 · Windows x64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-windows-x64.zip)
    - [233-r17 · macOS arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-macos-arm64.zip)
    - [233-r17 · macOS arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-macos-arm64.zip)
    - [233-r17 · macOS Intel · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-macos-x86_64.zip)
    - [233-r17 · macOS Intel · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-macos-x86_64.zip)
    - [233-r17 · Android 11+ arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-android.apk)
    - [233-r17 · Android 11+ arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-android-arm64.zip) · experimental
    - [233-r17 · Android 11+ x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-android.apk)
    - [233-r17 · Android 11+ x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-android-x86_64.zip) · experimental
    - [233-r17 · FreeDOS x86 · graphics VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-freedos-x86.zip)
    - [233-r17 · FreeDOS x86 · terminal 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-freedos-x86.zip)
    - Linux RISC-V 64 musl · graphics — no build
    - [233-r17 · Linux RISC-V 64 musl · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-linux-riscv64-musl.zip) · experimental
    - Windows NT 4.0 x86 · graphics — GDI panels tested on SP6a · i686
    - Windows NT 4.0 x86 · terminal — Win32 Console panels tested on SP6a · i686
    - MIR · c2m · Linux x86-64 · terminal — kernel runs, no Commander yet
    - WASM · WASI · Node.js · terminal — kernel runs, no Commander yet
14. <a id="compact"></a>**Compact builds** · [19 languages and test results](read.html?doc=language&lang=en#embedded) · [SHA-256](verify-downloads.en.md#abi1)
    Embedded includes Compact and the adapter sources. On Linux x86-64, Windows x64 and macOS, one loader installs both interfaces. FreeDOS has two separate loaders.
    - [233-abi1-r5 · Linux x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Linux x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Windows x64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · Compact 233-r5
    - [233-abi1-r5 · Windows x64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS Intel · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS Intel · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Android 11+ arm64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-abi1-r5 · Android 11+ arm64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · shared SDK, separate Terminal ZIP under Full
    - [233-abi1-r5 · Android 11+ x86-64 · graphics](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-abi1-r5 · Android 11+ x86-64 · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · shared SDK, separate Terminal ZIP under Full
    - [233-r17 · FreeDOS x86 · graphics VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r17-freedos-x86.zip) · no Embedded
    - [233-r17 · FreeDOS x86 · terminal 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r17-freedos-x86.zip) · no Embedded
    - Linux RISC-V 64 musl · graphics — no window module
    - [233-abi1-r5 · Linux RISC-V 64 musl · terminal](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-riscv64-musl.zip) · Compact 233-r5 · experimental
    - Windows NT 4.0 x86 · graphics — no build · no Embedded
    - Windows NT 4.0 x86 · terminal — no build · no Embedded
    - MIR · c2m · Linux x86-64 · terminal — Compact prototype with native libraries · no Embedded
    - WASM · WASI · Node.js · terminal — no build · no Embedded
15. **Commander features**
    - [File manager](read.html?doc=commander&lang=en) · [Database navigator](read.html?doc=db-navigator&lang=en) · [Microservice builder](read.html?doc=microservice&lang=en) · [Notepad](read.html?doc=notes&lang=en) · [Shared editing](read.html?doc=commander&lang=en#wwm)
    - [AI chat](read.html?doc=chat&lang=en) · [Local API](read.html?doc=agents&lang=en) · [MCP server over HTTP](read.html?doc=agents&lang=en#mcp) · [LMX interpreter](read.html?doc=language&lang=en#interpreter)
    - [LMX Paint](read.html?doc=paint&lang=en) · [Cross-platform, self-contained SSH terminal](read.html?doc=ssh&lang=en) · [LMX Math](read.html?doc=math&lang=en) · [MP3 player](read.html?doc=player&lang=en) · [Klava](read.html?doc=keyboard&lang=en)
    - [Calculator](read.html?doc=calculator&lang=en) · [ZIP archives](read.html?doc=archives&lang=en) · [Processes](read.html?doc=processes&lang=en) · [LMX Tools](read.html?doc=tools&lang=en#applications)
    - [Tables](read.html?doc=tools&lang=en#tables) · [QR code](read.html?doc=tools&lang=en#qr) · [Batch rename](read.html?doc=tools&lang=en#rename) · [Assemble PDF](read.html?doc=tools&lang=en#pdf) · [Audio editor](read.html?doc=tools&lang=en#audio) · [GPS tracks](read.html?doc=tools&lang=en#gps)
    - [Duplicates](read.html?doc=tools&lang=en#duplicates) · [Markdown](read.html?doc=tools&lang=en#markdown) · [JSON navigator](read.html?doc=tools&lang=en#json) · [Batch photos](read.html?doc=tools&lang=en#photos) · [GIF in Paint](read.html?doc=tools&lang=en#gif)
16. [Author’s page](https://michael0xf.github.io/lastcontact/michael0xf.html)
