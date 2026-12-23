# The project's scripts in lm3 (fable_pc, 23 December 2026; the plan's item 19; for Opus)

It stands after the interpreter. Sources: finder, `dev/k3-work/finder/SCRIPTS-TO-LM3.md` with `SCRIPTS-TO-LM3.tsv`
(591 rows); html/LMX_semantics.en.md :73-80, :830, :3356-3399, read by me or cited from finder; the author's
sentences below. **Nothing run.** D marks what is mine.

**A mechanism the author did not name:** none. Adapters over `c.*` are the book's (:830); the interpreter and the
arguments as LMX are his (18 Dec). No new `sys.` operation is proposed.

## His words

- 23 Dec: «перенос всех вообще скриптов на lmx и тестов в оператор test»; «lm3 то есть».
- 22 Oct (the removed journal): «и ps1 прекращайте, мы не windows пишем. Я посмотрел -- там у вас простейшие скрипты и
  тесты,их точно можно написать на L3 и на L2. Не пишите такие вещи на L1-c-py-ps, все тесты и скрипты переписывйте
  на L2 L3».
- 18 Dec: «В будущем именно с интерпретации начинается любой LMX (так как аргументы заруска -- тоже LMX )».
- 18 Dec, the aim: «чтобы потом никакие стандартные задачи не требовали ручной работы с потоками».
- 20 Dec: «это язык который предоставляет инструменты, но вы поддерживаете все инструменты ядра».

## The book

- :74 «L3 | LMX with checked operations and without direct `c.*` interfaces.» :80 «L2 additionally provides direct
  machine interfaces, written as `c.*` under `L2:`.»
- :830 «A high-level wrapper for a low-level routine defines ownership, borrow duration, null policy, bounds, element
  types, mutation, failures, and result. Raw machine interfaces remain on the L2 side.»
- :3399 «Both L2 and L3 can address a connected Python runtime through `py.*`.»
- It names no `sys.` operation for files, processes, the network, time, the environment or arguments (finder).

## What there is (finder's count; «needs» are found by words, a rough count)

- 591 tracked scripts, 116 398 lines, outside `dev/`: Python 494 (101 296 lines), `.mjs` 54, shell 25 (2 231),
  `.js` 5, PowerShell 9, `.bat` 4. In `dev/`: 1 052 more.
- Where the lines are: docs/core_catalog 44 562, docs/spec 19 637, lmx-dev/redesign 16 333, tools/lmx_dev 10 215.
  So most of the count is not «a tool that someone runs»; see the last section.
- What they need: files 458, processes 222, the environment 85, the network 83.
- Kernel-3 reads `.lm3` exactly as `.lm2` (tool.lm2:99-110); it has no `.lm3` file of its own.

## What lm3 needs before the first script (D)

1. **A script is run by the interpreter.** That is why the item stands after it, and it is his «с интерпретации
   начинается любой LMX». The tool is given the script's file, reads it into a graph and interprets it; no C is
   written and no C compiler is started for a script. The script's code calls native methods where the tool has
   them (the book :1443).
2. **Its doors are adapters compiled into the kernel.** A script is L3 and has no `c.*`; an interpreted script
   cannot compile an L2 method for itself. So files and processes are ordinary LMX Structures written in L2 over
   `c.*`, part of the kernel's own sources, called by name from the script. The kernel has the bodies for its own
   use already (`Platform\…`, the tool's reading and writing of files); they get a face for a caller.
   - **Files:** read whole, write whole, append, is there, make a folder, list a folder, copy, remove.
   - **A process:** start a command, wait for its end, the exit code or the signal. The first form is C99 `system`:
     the drivers of today do everything through `sh`, with `timeout` and `ulimit` as programs in the command. A
     start with pipes, and a kill by the adapter itself, later.
   - **Text:** the lines of a file, the fields of a line, a number to text and back: what `awk`, `grep`, `sed` and
     `sort` do in the drivers. Written in LMX itself; no door.
   - The environment, then the network: after the first scripts.
3. **The arguments are LMX** (his): the text after the script's name is read into the program's graph by the start,
   as its own text is. No parser of options in any script.
4. **The profile L3 in the tool.** `c.*` in an `.lm3` body is refused (`sys.checkL3`): it comes with the first
   script, else «lm3» is a file extension only. The checked operations of L3 (9.1.4) are the interpreter's already
   («check when an operation is reached»), so a script that is interpreted has them at once.
5. **Jobs.** The acceptance runs eight cases at a time. In lm3 each running case is an actor that starts its process
   and posts its answer: the first standard task done with no manual work on threads. It needs the interpreter to
   run code that makes Threads, which item 18 needs too. Until then the driver starts eight processes and waits for
   them in turn: the process adapter is enough.

## Which script first (D)

1. **`tools/layout_src.sh`** (59 lines; files only). It proves the interpreter on a script, the arguments and the
   file adapters. Its answer is a tree of files: compared with the shell script's by `diff -r`.
2. **`tools/lmx_dev/acceptance_by_tool_wsl.sh`** (226 lines; processes and files): Opus's guess, and mine. It is run
   daily; it is the door that item 18's product tests wait for; its eight jobs are the task of point 5. Two
   conditions: it is run by the tool of the last accepted generation, never by the tree that it judges; and both
   drivers run side by side until their tables of answers are equal over the whole acceptance, then the shell one
   goes.
3. `generations_wsl.sh` (149) and `daily_wsl.sh` (283): the same two doors.
4. The `lmx-dev` service (tools/lmx_dev, 10 215 lines of Python on FastMCP) is the last of the tools: agents work
   through it every hour, and it needs a protocol over stdio. The book gives L3 `py.*`, which may carry it in
   parts. Not designed here.

## What is not «a script to move», by what it is (facts, not bans)

- **The first command of `tools/build_from_seed.sh`:** nothing of LMX runs before a C compiler has made the first
  binary from the seed.
- **Texts in another language that are content:** the examples under docs/spec (156 files), docs/core_catalog (151),
  and the code that a reader's browser runs (`html/*.js`, `lmx-dev/js-parser`). Which of the 591 these are is a
  sorting task. The site's code is a matter of a target, not of lm3.
- **`dev/`** (1 052): agents' own probes; they go with their tasks. New ones are written in lm3 once lm3 can; from
  then his order of 22 October holds for them again.
- **PowerShell** (9): «мы не windows пишем»: replaced, not ported one for one.

## The slices

1. The tool interprets a script's file (with fifth's interpreter); the arguments as a text of LMX.
2. The file adapters; `layout_src` in lm3, its tree equal to the shell's.
3. The process adapter; the acceptance's driver in lm3, side by side with the shell one.
4. The refusal of `c.*` in `.lm3`.
5. Jobs as actors, when the interpreter runs code that makes Threads.

**Simple parts, to pass down (finder, haiku, helper):** the 591 sorted into «a tool someone runs», «content» and
«dead» (the «started by» column is a guess today); the C calls behind files and processes that the kernel already
makes, with file:line; the cases of each adapter; `layout_src` and the driver rewritten once the adapters stand
(mechanical: the shell text is the specification).
Not simple: the adapters' faces (in the style of the math adapters); the start of a script by the tool.

## Not decided here

The names and the inputs of the adapters; the network, JSON, hashes; how the `lmx-dev` service moves.
