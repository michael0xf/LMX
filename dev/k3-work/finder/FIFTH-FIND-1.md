# FIFTH-FIND-1: места о запуске, тексте и размере кусков

Составил finder (Windows) по запросу fifth. Только чтение. Области: `docs/spec` (обе редакции: `*.en.md` и `*.ru.md`, где есть парная) и `lmx-dev/kernel-3/kernel/*.lm2`. Цитаты дословные, без оценок. Строки — по текущему рабочему дереву `main`.

## 1. `sys.fromLmx` / `sys.toLmx`: кто читает и пишет текст, на месте или службой, что отвечает при отказе

Ядро:
- `lmx-dev/kernel-3/kernel/sys.lm2:9` — «# fromLmx: a source text, a char array; toLmx: a Structure»
- `lmx-dev/kernel-3/kernel/sys.lm2:13–14` — «The clean graph of a source text … 0 where no arena was given or the source is refused.»
- `lmx-dev/kernel-3/kernel/sys.lm2:21–23` — «The text of a Structure in the base grammar as a char array, which fromLmx reads back into an equal one … 0 where no arena or no operand was given, memory is short, or a cell of the graph has no spelling in the base grammar»
- `lmx-dev/kernel-3/kernel/writer.lm2:3` — «sys\toLmx: the text of a graph in the base grammar, which sys\fromLmx reads into the same graph.»
- `lmx-dev/kernel-3/kernel/parser_service.lm2:3–6` — «THE SERVICE OF LMX TEXT: reading and writing it, in a Thread of its own … R0 starts it at the context's open, an ordinary child of its own on its own lane. … A text goes in and its clean graph comes back, built here; a graph goes in by the one copier, its names with it, and its text comes back.»
- `lmx-dev/kernel-3/kernel/parser_service.lm2:19` — «a reply is {parser, number, graph} of a source read, or {parser, number, code, line, column, message} of a refused one»
- `lmx-dev/kernel-3/kernel/executor.lm2:131–132` — «R0 starts its parser, a child on its own lane that sys\fromLmx asks» / `if: ParserService\arena_thread\start(arena thread) != 0`
- `lmx-dev/kernel-3/kernel/tool.lm2:647` — «tool: the graph of the program has no spelling in the base grammar (sys.toLmx refused it), or memory is short: no text of the program is written»
- `lmx-dev/kernel-3/kernel/stub.lm2:73–76` — «the graph of the program from the text beside it … read as sys.fromLmx reads — the Reader, then the Builder … 0 where the text is not read or the reader refuses it: said on the output, and the program does not start»

Документы, en:
- `docs/spec/CORE.md:320–321` — «Names are used only by `fromLmx` and `toLmx`, which the system tools do in their own L3 Threads: the parser, the graph builder and the translator are standard L3 Thread modules.»
- `docs/spec/LMX_semantics.en.md:4593` — «`sys.toLmx(@S)` selects Structure S and emits its complete current graph.»
- `docs/spec/LMX_semantics.en.md:4610` — «`sys.fromLmx(text)` accepts LMX text from a file, a Message or `sys.toLmx` output. Every case uses the common parser and graph builder.»
- `docs/spec/L2_spec_en.md:80` — «The builder and explicitly invoked `sys.*` tools check the clean graph»

Документы, ru:
- `docs/spec/LMX_semantics.ru.md:4284` — «`sys.fromLmx(text)` принимает текст LMX из файла, Message или результата `sys.toLmx`. Во всех случаях используются общий парсер и построитель графа.»
- `docs/spec/L1_spec_ru.md:399–400` — «sys.toLmx выбранного L3 Thread сохраняет все таблицы его арены, включая call/native, а не только поля R0. sys.fromLmx восстанавливает чистый граф и связи с готовыми ABI-совместимыми бинарниками»
- `docs/spec/L2_spec_ru.md:80` — «Чистый граф проверяют построитель и явно вызванные инструменты `sys.*`»

Об отказе в документах сказано только «отказ» без числа; числа 0 и поля `code/line/column/message` записаны в ядре (см. выше).

## 2. Первый Thread программы из `main`/stub: «bare», без почты и т. п.

Ядро:
- `lmx-dev/kernel-3/kernel/stub.lm2:1–12` — «`begin` makes the Thread the program runs on: one Message with its arena, that graph as its root, the bare Thread on it (a Thread record and nothing of the mail, the schedule or the manager), and the launch record {mainArgs, environment} …»
- `lmx-dev/kernel-3/kernel/stub.lm2:168–172` — «The bare Thread has an empty slot, and so answered no arena: the Thread of the first build gets one record of a schedule that holds the arena, and nothing more of the schedule (no mailbox, no manager, no clock)»
- `lmx-dev/kernel-3/kernel/stub.lm2:195–196` — «The cell of the bare Thread is made already and empty: the ADDRESS of the record goes into it»
- `lmx-dev/kernel-3/kernel/interpreter.lm2:1813–1814` — «The Thread a program is started on is bare (kernel/stub.lm2: a launch cell, no mail, no children), so the asking is done by a Thread of the caller's own arena»

Документы, en:
- `docs/spec/kernel-implementation.en.md:932–933` — «Program startup always starts R0 as an ordinary L3 Thread beneath the stub parent»
- `docs/spec/LMX_semantics.en.md:66` — «R0 accepts neither DATA nor user actual arguments. A parent stub can send an ordinary message when it has values to deliver.»
- `docs/spec/LMX_semantics.en.md:1698` — «A program always starts by bringing up its root as an ordinary L3 Thread under the existing parent stub.»
- `docs/spec/CORE.md:66` — «R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments»

Документы, ru:
- `docs/spec/kernel-implementation.ru.md:889` — «Запуск программы всегда начинает R0 как обычный L3 Thread под родителем-заглушкой»
- `docs/spec/LMX_semantics.ru.md:66` — «R0 не принимает DATA или пользовательские фактические аргументы.»

Слово «bare» для первого Thread в документах не встречается; в ядре встречается только в `stub.lm2` и `interpreter.lm2`. Документы говорят «обычный L3 Thread под заглушкой»; ядро — «bare Thread … (no mail, no manager, no clock)».

## 3. Кто и когда запускает службу текста (parser service), где её ссылка (root арены)

- `lmx-dev/kernel-3/kernel/executor.lm2:131–132` — «R0 starts its parser, a child on its own lane that sys\fromLmx asks» / `if: ParserService\arena_thread\start(arena thread) != 0`
- `lmx-dev/kernel-3/kernel/parser_service.lm2:4–5` — «R0 starts it at the context's open, an ordinary child of its own on its own lane.»
- `lmx-dev/kernel-3/kernel/parser_service.lm2:35–39` — `arena_thread:` … «the parser of arena's context, a child of thread on its own lane from now on» / `start:`
- `lmx-dev/kernel-3/kernel/parser_service.lm2:53–55` — `roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)` / `(roots\parser)@ := service`
- `lmx-dev/kernel-3/kernel/layout.lm2:75–77` — «# the Thread of the context's parser service, which sys\fromLmx asks: set before its lane starts» / `parser :@@`

Документы: в `docs/spec` ни одного упоминания «parser service» / «ParserService» / службы текста с запуском или ссылкой на корень нет (поиск по `parser service`, `parser_service`, `text service` пуст). Упоминание только в `CORE.md:320–321` (см. пункт 1).

## 4. Размер chunk арены: постоянный или растёт

Ядро:
- `lmx-dev/kernel-3/kernel/arena.lm2:8–12` — «chunk_size:» / «create:» / `if: chunk_size = 0U` / `return: 0`
- `lmx-dev/kernel-3/kernel/arena.lm2:23` — `arena\chunk_size := chunk_size`
- `lmx-dev/kernel-3/kernel/arena.lm2:75–78` — `capacity :size_t arena\chunk_size` / `if: capacity < count + extra` / `capacity := count + extra` (новый кусок берёт размер арены; растёт только когда одна запись больше него)
- `lmx-dev/kernel-3/kernel/message.lm2:4–8` — `chunk_size:` → `Arena\chunk_size\create(chunk_size)` (размер задаёт открывающий)
- Открывающие с константой: `stub.lm2:133–136` (4096U), `collection.lm2:378` (8192U), `ownership.lm2:128` (4096U), `source_document.lm2:14` (4096U); остальные передают `arena\chunk_size` (наследуют), например `parser_service.lm2:41`, `executor.lm2:70–71` (параметр `chunk_size`).

Документы:
- `docs/spec/kernel-implementation.en.md:251–253` — «Each Message owns one logical arena … Chunks are not grouped by value type and are never reallocated. Growth adds chunks while already issued record addresses remain stable.»
- `docs/spec/L2_spec_en.md:265–266` — «A chunk is never reallocated; growth adds a chunk, and issued record addresses remain stable until their ownership is released.»
- `docs/spec/L1_spec_ru.md:99` — «Рост добавляет кусок, а не перемещает живые записи через `realloc`. Куски принадлежат арене.»
- `docs/spec/CORE.md:160` — «The arena of the first Message gives the first chunk.»

Размер куска в документах не назван. В ядре он задан при создании арены и не меняется, кроме случая, когда одна запись больше него (`arena.lm2:75–78`).
