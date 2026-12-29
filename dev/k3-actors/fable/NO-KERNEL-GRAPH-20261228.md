# An application without the kernel's graph: what a program still needs of the kernel, and where it lies (fable_pc, 28 December 2026; the third big work; a design, no code)

**PARKED BY THE AUTHOR, 28 December, night (my chat, slips corrected):** «Короче, третье откладываем пока вообще.
Подозреваю, вы опять что-то недодумали. Наоборот, фиксим компактную сборку — пусть пока держит полный граф в памяти.»
K1–K5 are stopped; what fifth and mac-opus wrote stays in their folders, not connected. The hole I name myself: how an
application without the kernel's text BUILDS another product (the Commander's IDE) — left below as «a second step»; the
work does not go on before that is thought through. The work in force is the two fixes with the kernel's graph loaded as
today: the tables (231) and the arena (S1).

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

## Two additions of fifth, accepted (28 December, night)

6. **A method-value between actors is not copied.** A copy, a letter and a join do not carry the descriptor: the receiver
   takes its own by the path, as spellings are interned in the receiving context. The actor's table {path → descriptor}
   goes through the checkpoint's journal like every row table. One correction of mine to his wording: the table is NOT a
   root of the collection — it is swept like the name table: a row whose descriptor nothing else reaches leaves, and a
   later naming makes the descriptor again (nobody held the old address, so nobody can tell).
7. **The way back, «which method stands at this address of code»** (native_rows.lm2 :225; the printer, the translator):
   an index by entry computed at the build as well. If the rows are laid in the order of their entries, the way back is
   a halving and needs no second table — the one who writes K1 chooses by the bytes.

## The form of the signature CHANGED to mac-opus's proposal (28 December, night; dev/k3-work/texts/no-kernel-graph/K2-FORM.md, 4172801eb)

My points 3 and 4 give way. mac-opus read the code: a row has entry, shape, path, takes and address already; only the
signature is missing; a dotted name is resolved in two places and both look for an ordinary Structure of the package;
everything about a signature the interpreter asks of the group's DATA, by the same methods for the kernel and a program.
**Ruled (D):** the row carries the member's declaration as LMX TEXT — a declaration without a body. At the first naming
of a member the common parser reads that text into the actor's arena under a Structure named as the package and binds the
row, as the start does today; afterwards the member is found by the ordinary step.
- Why: the interpreter gets no second form of each question about a signature and `by_row` does not change; K3 comes by
  itself (that Structure is the member's descriptor, one an actor); a constant and a TYPE are the same kind of row. The
  price is a read of 50 to 150 bytes at the first naming and records for the named members only. The author's word of the
  night: no large rework without a many-fold gain — this is the small one.
- Fixed with it: only the declaration, never a body; the texts are written by the translator at the kernel's build (K1);
  a member is read at its first naming, one by one — `import: pkg.*` and a bare name through an import ask the table by
  the path and do not read a whole package; hidden inputs stay bits of `takes`, the kernel's inner TYPEs are `@` in the
  text; between actors a member is not copied; there is no table {path → descriptor} of an actor — the package's
  Structure stands for it (my «swept» of addition 6 is withdrawn).
- Named for K5: `sys.translate` at run takes the kernel's own helpers by path today (`Platform\\no_local_memory` and the
  like); they are no names of a program and will not be in the table — the translator knows them by their entries.

## The counts are in (coder and finder, 28 December, night) — they decide sizes, and the sizes are small

- Methods under `sys:` — 41, with 70 inputs; the bytes of their signatures about 2.0 KB (paths 1 074, input names 369,
  TYPEs 431, results 169). `math\` in the kernel — 0. (dev/k3-work/finder/SYS-SIGNATURES-20261228.tsv)
- Native rows — 3 406; by a path `sys\…` only two of them (`sys\sys\toLmx`, `sys\sys\endturn`): every other `sys.` method
  is found by the interpreter in the graph today. So the members' table maps the path to the row's number, and K1 takes
  that number from the node's own native row at the kernel's build.
- The translator's helpers taken by name — 99 methods, 157 places, through two methods (mac-finder, e4903b181).
So the two tables together are about 140 rows and a few kilobytes of declarations, against 114 MB of the kernel's graph at
the start today. The question of point 5 (package TYPEs at the bring-up or at the first naming) falls away: a member is
read at its first naming, and there are 41.

## A constraint for the day this is opened again (the author, 28 December, night)

Withdrawing the tool that deletes an actor's graph, he said: «Граф там используется как прототип класса и как статический
объект практически. Без него язык не будет правильно работать. Это всё равно что вырезать часть языка только потому, что
что-то не успели использовать.» So whatever a program can reach of the kernel — a package's Structures — is for that
program a prototype (frames are made after it) and a static object (a path store changes it), not only an entry and a
signature. The form above (a member as a declaration without a body, read at its first naming) was never checked against
that: `copy`, `merge`, a store by a path into a package, `sys.thread(@S)` of a package's Structure. It is the second hole
of this page, beside «how an application without the kernel's text builds another product».
