# An application without the kernel's graph: what a program still needs of the kernel, and where it lies (fable_pc, 28 December 2026; the third big work; a design, no code)

D, mine: the form and the slices. The rule is the author's. **Read:** finder's list of the readers
(dev/k3-work/finder/KERNEL-GRAPH-READERS-20261228.md, incomplete by its own word); coder's page on what a call reads from a
kernel method's node (dev/k3-work/coder/KERNEL-CALL-READS-20261228.md, cc518dc6d); fifth's five difficulties (his letter);
semantics ru :4046-4047 (the native descriptor); the contract #start-modes as mended tonight. **Not read:** the interpreter's
finding of a name, native_rows.lm2, the stub's start. **Nothing run.** Counts marked «awaited» are coder's.

## The author's words (28 December)

«Граф ядра не нужен и в приложении полном. То есть приложение полное — это компактная сборка + все графы всех программ,
если их загрузить.» «Запиши правило для компактной сборки: граф пакуем только загрузчика. Граф ядра … не хранится никогда
в памяти и, соответственно, не поставляется ни с какими сборками. В полную сборку также не входит граф ядра, он только в
git.» «это ядро, все решения делайте максимально оптимизированные как по скорости, так и по памяти.»

## What a program can ask of the kernel at run, and nothing more

A program does not see the kernel's own groups (ruled 28 December, WALK-NOTES section 96): its names of the kernel are the
members of the packages reached by the dot — `sys.…`, `math.…`, a library's. So of the kernel's 3 342 methods with machine
code, and of all its constants and TYPEs, only those members need anything at run beyond their machine code:

| A program writes | It needs | Not the text |
| --- | --- | --- |
| a call of a package's method | its entry, the bits of what it takes, its signature: the inputs in order with their names, kinds and TYPEs, the result's TYPE (coder: exactly what the interpreter reads from the node today; the same functions serve a program's own method) | — |
| a package's constant | its TYPE and value | — |
| a package's TYPE | its description | — |
| a package's method as a value — `@(path)`, a handler of `post:`, a printed value | an identity: one Structure for that path in the actor | — |
| the TEXT of a kernel method (`sys.toLmx` of it) | refused by words: the kernel's text is no part of the process | read the sources as a program |

## The form

1. **A table of the package members lies in the binary as read-only data,** made by the translator when the kernel is
   built — where the kernel's graph exists, on the developer's machine. A row: the member's path; its kind (method,
   constant, TYPE); for a method its entry, the bits and the signature; for a constant its TYPE and value; for a TYPE its
   description in rows. It is the present `lm_native_rows` grown by the path and the signature. It takes no arena, is not
   built at the start, is shared by every actor, and is found by a hash made at the build (the set of paths is known then,
   so the place of each is computed once and no key is ever missed for long).
2. **A path with the dot is resolved by that table,** in the interpreter and in a text read at run (`sys.fromLmx`,
   `sys.translate`) alike. A name of the kernel that is in no package is «the name is not declared», on every road.
3. **A call by the row:** the interpreter gives the inputs by the row's signature and enters by its entry. The hidden
   first input of a `sys` operator (its `arena`) and the hidden graph input are bits of the row, not described TYPEs — so
   the kernel's inner TYPEs (`KernelArena`, `KernelLmx`) need no description at run.
4. **A member as a value:** the first time an actor names `@(path)` its descriptor Structure is made from the row in that
   actor's arena and kept in the actor's own table {path → descriptor}; every later naming gives the same address. It is
   the book's native descriptor (semantics :4046). Printed, it is its path.
5. **The TYPEs of the packages** that signatures name are made in the canonical part from their rows, once. Whether at
   the bring-up of the base or at the first naming is decided by their count (awaited).
6. **The start reads no text of the kernel.** The text beside a product holds the loader's graph alone. `kernel_end`,
   `system_end`, the sealed chain of the kernel's items and its sealed tables go; «is this node the kernel's» has no
   object. Whether a product has the translator, the interpreter, a door for documents is a matter of the libraries it
   is built with — «всё или ничего» — and is asked of the build, not of a graph.
7. **The kernel's text is an input of a job:** a product's build on a developer's tree and the kernel's own tests load
   the sources as a program, by the builder, for that job. (A product linked with the ready build instead of translated
   with the kernel's methods again is the second step; it waits for sizes and times.)

## fifth's five difficulties, each answered

1. *The signature and the TYPEs it names* — the row carries them; inner TYPEs are bits (point 3); package TYPEs from rows
   (point 5).
2. *Programs name constants and layouts too* — a package's constants and TYPEs are rows (point 1). The kernel's own
   `status\ok`, `import: @layout` are not a program's names; in a text read at run they are «not declared».
3. *A kernel method as a value* — the descriptor made once an actor (point 4).
4. *The boundaries* — go; «whole» is what the build holds (point 6).
5. *Size* — about 800 thousand names and the sealed tables leave every process; a build still reads the sources (point 7).

## Slices, each judged by the whole table and by speed's account

| Slice | What | Its own judge |
| --- | --- | --- |
| K1 | The translator writes the table at the kernel's build: paths, kinds, entries, bits, signatures; constants; TYPEs | the table's bytes and rows; every package member of today has a row |
| K2 | A path with the dot is resolved and called by the row — with the kernel's graph still loaded, both answers compared | not one row of the acceptance answers otherwise |
| K3 | A member as a value: the descriptor an actor, its table | `post:` handlers, `@(path)`, printing |
| K4 | The start reads no text of the kernel; the text beside a product is the loader's; the boundaries and the sealed chain removed | the arenas at the start up to 1 MB; the Commander not above 25 MB of process |
| K5 | The kernel's sources as the input of a job: the tool reads them when a build asks; the kernel's own tests as such jobs | a product's C byte for byte as before; the time of a product's build beside the last |

## Counts awaited (coder), which decide sizes, not the form

How many members a program can name by a package path; the bytes of their signatures; how many package TYPEs the
signatures name; which rows of the acceptance name a kernel-internal group from a program's part (section 96).
