# `include`: a package reached from the frame (fable_pc, 24 December 2026; decided on the author's delegation)

Nothing run by me. The probe is mac-opus's; the searches are finder's. What is mine is marked D. The decision is
mine and not the author's rule: he left it to me («В общем include решай сам. Я сейчас не соображу», then «Подумай
хорошо и сделай как правильней будет»).

## His words

- 16 December (LMX_blog/2026-12-16-dot-only-without-include.md): «библиотеки ядра пишутся через точку только без
  непосредственного include исходников … если сверху include "math.lm2" то ежу понятно что структура тамошняя уже не
  "math.sqrt" а "math\sqrt"»; «точка сигнализирует что нечто подключается, а непосредственный include очевидно
  вносит в namespace кастомную структуру к которой писать точку это костыль. Если вы в ядре напишите точку и не
  сделаете include _это должно работать и надо на это тест_».
- 24 December (LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md): «Граф лежит как написан только бещ
  форматирования!! И все остальные: merge, import это только кадр! include это тоже кадр!»; «пока делаем именно
  доступ из кадра потому что эттюо обычно библиотеки и не будем же мы в каждый актор их копировать чтобы мегять их
  граф».
- 18 December: «НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО»; 6 December: only immutable data is shared between Threads, no
  locks.

## The book

- html/LMX_grammar.en.md, the paragraph on packages: «Every kernel package separates its first field with one dot …
  Import a package with `import: math.*` … One dot between an initial identifier and its first member is accepted
  for any identifier root … name resolution determines whether the name exists and what it denotes.»
- html/LMX_semantics.en.md 15.3.2: «When executed, `import` reads one or more explicit sources and exposes their root
  constant declarations … An `import` record may be stored in DATA, but it acts only when reached by the consumer.»
- 15.6, the eternal branch: «a sealed branch qualified by both `independent` and `immutable` … Another Message's
  reference to a retained branch is an external terminal for its collector; ownership stays with the branch's owner.»
- 17.3.1: «A namespace is the set of places available to an execution; it is not a second copy of the source graph.»

## The decision (D)

1. **The cell stays.** `include: "file"` is a written cell of the graph and stays one; nothing of the file is put
   into the including graph, at the build or later; `sys.toLmx` prints the cell.
2. **`include` and the dot are two ways to one thing, a package.** The dot reaches a package by its name without
   naming its source (`math.cephes\sqrt`, `import: math.*`). `include` names the package's source, and then its root
   Structures are reached structurally at that level (`math\…`). That is what `import` gives, with a file's root as
   the source: **`include` is the `import` of the root of the named file's graph.** So one mechanism, the import's:
   the cell stays, the lookup goes through the cell, nothing is stored. The grouper's one lookup of a name reads a
   level's own cells, its imports and its includes, then climbs.
3. **The package's graph is built once and shared.** It stands outside every includer's graph: sealed, immutable,
   one for the process (the book's eternal branch); an includer's reference is an external terminal. No copy in an
   actor. This is not a choice of mine beside his words but their consequence: what is not copied into each actor is
   shared, and only immutable data is shared.
4. **Writes.** An includer reads the package's places and calls its methods. A store into the package's graph is
   refused by the ordinary rule for immutable data, not by a rule of `include`. Who wants a graph of his own to
   change takes `copy` or `merge` (their result is in his frame), or puts the file among his own sources.
5. **Who builds it.** In a product the tool: an include line names a file of the system's side exactly as the
   recipe's `packages:` does today (between the kernel's cells and the program's); the methods the program reaches
   are compiled in; the text stands beside the binary and is read by the actor of the kernel that needs the graph
   (the interpreter, `sys.toLmx`), as the kernel's text is. For a text read at run by `sys.fromLmx`, the reader reads
   the file into such a branch when a consumer first needs a name of it.
6. **Details.** A path in an include is relative to the file that writes it. The same file included by several
   texts is one package. An included file's own includes serve its own graph and expose nothing to its includer
   (as `import` lifts no nested names). `include: "<header>"` is the same cell read by the C door, which prints the
   directive.

## What it settles elsewhere

- THE-START, share 3: a library is no part of the including actor's graph, so a program's own text stays small; a
  kernel Structure a program wants to read by a path is reached through a package (the dot or an include), never by
  the kernel's cells standing in the program's root.
- KERNEL-NAMES, slices 2 to 4 (the dot reaches the kernel; the second look goes): the include is the third way to
  the same package and needs the same resolver.

## Today, and the order

- The kernel does not have the form: `include: "inc_other.lm2"` answers 11, «an include or foreign path is a header
  name in angle brackets» (mac-opus's probe). That refusal states a rule the book does not have; it becomes 15,
  «not written yet» (Opus places it), with a row in finder's NOT-WRITTEN-YET.
- The form is written after share 2 of THE-START and with KERNEL-NAMES slice 2, since all three need the one
  resolver. Cases, known beforehand: `include` then a structural path gives the same value as the dot without the
  include; `sys.toLmx` of the includer prints the cell and none of the file; a store into an included place is
  refused by the words of immutable data; two actors that include one file read one graph (the same address).
- The book: one sentence of the grammar (the patch include-into-namespace.patch, 6aeec29aa). docs/spec:
  #composition-result-in-frame (0a2cebd38).
