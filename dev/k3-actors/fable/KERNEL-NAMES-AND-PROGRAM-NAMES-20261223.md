# The kernel's names and a program's names (fable_pc, 23 December 2026; for Opus, then coder)

> **29 December 2026, two words of the author in one night; the LATER one stands.** First: «Это пример не двух Model, а массива указателей на совместимые с Model структуры.» Then, his order: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов!» So a place declared with a Structure TYPE and no source DOES hold a new instance, and an instance is made only as merge makes it (the deep copy with one map, 14.3.3) by ONE maker, merge's copier. What this page says of instances stands in substance; the byte-copying maker it describes leaves (WALK-NOTES sections 105 and 106).

Sources: finder, `dev/k3-work/finder/KERNEL-NAMES-AND-PROGRAM-NAMES.md` (d6456c5f9), read by me; the book's
grammar :1085-1093 and semantics 15.3.2, 17.1, 17.4, read by me; `tool.lm2:430-440, 659-660`,
`builder.lm2:123-131`, `l1_cname.lm2:1-4` as finder quotes them. **Nothing run.** D marks what is mine.

## The fault

A program that declares a Structure named `Service` is refused, because the kernel has one. The kernel has **100
names at the root** (96 Structures under `immutable:` and `prototype`, `layout`, `sys`, `tls`); finder marks 54 of
the 96 as words a program would write itself (`Arena`, `Builder`, `Calls`, `Clock`, `Graph`, `Memory`, `Message`,
`Names`, `Post`, `Reader`, `Service`, `Text`, `Thread`, `Tool`, `Types` …). The number grows with every file of the
kernel.
**Where the two become one:** the tool joins every source of the kernel into one text and one root, and the
program's own file «continues that root» (`tool.lm2:430-432`; `Builder\arena_root_bytes_count_refusal\continued`,
`builder.lm2:123-131`). **Part of this is my own page:** PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md says «P's
Structures become fields after the kernel's» and «P finds the kernel lexically, as fields of the same root». That
sentence is against the rule below, and I withdraw it there.

## The rule (the book and the author; nothing new)

- The grammar, :1087: «Every kernel package separates its first field with one dot and later steps with `\`:
  `math.cephes\sqrt`, `sys.c\layout`, `crypto.monocypher\crypto_aead_lock`. Import a package with `import: math.*`.»
- :1089: «An ordinary user Structure with the same name retains its own paths, such as `net\layers`.»
- :1091: «One dot between an initial identifier and its first member is accepted for any identifier root … The
  known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and
  what it denotes.»
- :1093: «`include` inserts the named file into the current source. When that file declares a kernel package, the
  name is a Structure of this text and its fields stay structural».
- The author, 16 December (LMX_blog/2026-12-16-dot-only-without-include.md): «точка сигнализирует что нечто
  подключается, а непосредственный include очевидно вносит в namespace кастомную структуру к которой писать точку
  это костыль. Если вы в ядре напишите точку и не сделаете include _это должно работать и надо на это тест_».
- The semantics, 15.3.1: «Directory scanning, process-wide search, and automatic publication of queried names are
  not part of linking.» 17.1: «R0 has no enclosing lexical scope.»
- The book itself writes the kernel's Thread with a dot: `Thread.children`, `Thread.parent` (15.5.2, 15.7.2).
- The author, 22 December: «никаких костылей-запретов или костылей-разрешений».

**So:** a text has, for every Structure of the kernel, one of two states. *Included:* the kernel's source is part
of this text, the Structure is a name of its root, reached with `\`. *Connected:* it is not, and the Structure is
reached with a dot, `Platform.text_code\line(…)`. A program is in the second state. Its root holds its own names
only, and a program's `Service` clashes with nothing. No list of reserved names and no refusal «this name is the
kernel's».
**What a program sees of the kernel with nothing written:** the book has no sentence (finder). D: nothing of the
100 names bare. It has the words of the language, the system TYPEs, `length` («globally available», 17.4),
`parent`, and every package through its dot, `sys.` first.

## The form (D): two roots, told apart by what the build already says

The product's graph has the kernel's root and the program's root. **The fact that tells them apart exists:** the
recipe's `components:` are the system and the program file with the folders of `program:` are the program
(`recipe.lm2:43-46`; the same fact the `running` check uses), and the tool already counts where the program's cells
begin (`tool.lm2:432-433`: «the number of the root's cells between the two … the first line of the C says it»).
- **A bare name** in a program's text is looked for in the program's root, back and up its own lexical tree, and
  nowhere else (the author, 29 November: «только по лексическому дереву назад и вверх»).
- **A dotted first step** `K.member` in a program's text is looked for among the kernel's root.
- **The kernel's own text** finds the kernel's names bare, as today, and never a program's.

| Mechanism | What it does |
| --- | --- |
| the C name of a method | `l_` + the readable path + the hash of the whole path (`l1_cname.lm2`). A program's method has its root in the hashed path; the kernel's paths are as they are, so **the kernel's C is byte for byte as before**. |
| the splice of the kernel's C | unchanged: «a method is the kernel's when its Structure was in the graph before the program was read» is the same boundary. |
| `sys.toLmx` | of the program's root, the program; of the kernel's, the kernel. The product's saved text keeps the kernel's part as it is and the program's after it, as the boundary has them today. |
| the start | his picture of 21 December already has two: the commands build the kernel's imprint, and «обычную программу поднимает уже работающее ядро через fromLmx». |
| the interpreter's lookup | the same rule as the walk's: bare in the Thread's own root, dotted among the kernel's. |
| `sys.translate` of a source in a running program | the new text's root is its own; never a continuation of the kernel's root. |
| `sys.thread(@Counter)` | the made Thread's root is the copy of Counter; it reaches the kernel by the dot like any program. |

## The tests and the examples

**A test of the kernel's own records is kernel code; a test of the language is a program. Both exist** (finder):
- `kernel-3/tests`: 192 of 505 reach a kernel name bare (`Platform` 158 files, `Memory` 95, `Types` 73, `Arena` 62,
  `Thread` 60 …); 313 reach none and are programs already.
- the books' examples: 83 of 114 reach one, and almost only to print: `Platform\text_code\line` (135 places),
  `Platform\text\line` (20), `Memory\left_right_count\compare` (17). They are programs: these 172 places become the
  dotted form.
- **A kernel test says that it is kernel code where a build says what its components are, in the recipe** (D): it
  is built as a component, in the included state, which is what «continues the root» does today. No word is added
  to the language. The exact spelling in the recipe or in the row of the acceptance is coder's and Opus's; one
  constraint: the two words the recipe has.
- `import: @layout` stands at the head of 448 tests and 113 examples. In a program it names a kernel root bare;
  there it becomes `import: layout.*` (the grammar's form) or goes where nothing of `layout` is used.

## The slices

0. **A probe, no code** (haiku, when WSL answers): does `Platform.text_code\line("x" 1)` translate from a program
   today; `sys.` does. And where exactly the second `Service` was taken for code (finder did not find the place;
   mac-opus saw it).
1. **The program's own name wins.** A bare name in the program's text is looked for among the program's own root
   cells FIRST; a program's method has its root in its C name. A case: the six lines with `Service`, and a program
   with a Structure `Thread` and a method whose path equals a kernel method's. Proof: those two give their values;
   the kernel's C and every other case byte for byte as before. **Until slice 4 the kernel's root is still looked
   in second, so nothing breaks; that second look is scaffolding and has a day of removal.**
2. **The dot reaches the kernel:** `K.member\…` for every root Structure of the kernel, and `import: K.*`; the test
   the author asked for on 16 December.
3. **The texts move:** the 172 places of the examples to the dot; `import: @layout` in programs; the 192 kernel
   tests marked as components. Mechanical.
4. **The second look goes:** a program that names a kernel Structure bare is told «the name is not found», the
   ordinary refusal. Proof: no program in the tests or examples reaches a kernel name bare (finder's count is 0).
5. **Two roots in the graph itself:** the program's root a Structure of its own with no parent; `sys.toLmx`,
   `fromLmx`, `parent`, the interpreter, `sys.translate`. With `sys.thread`.

**Simple parts (haiku, helper, mac-haiku, finder):** the probe of 0; the cases of 1; the rewriting of 3; the count
that proves 4. Not simple: the lookup of 1, the dot of 2, the roots of 5.

## Not decided here

- `Thread` in `worker :@Thread` is a TYPE the language gives, and must be found as a TYPE. Today the kernel's
  Structure `Thread` at the root answers it, and `Thread` is not among the spellings of the system TYPEs
  (`types.lm2`). fifth meets it first.
- Two Structures of one name inside ONE root are lawful by the book («A repeated name is selected by a zero-based
  occurrence»; «An ambiguous reference needs a prefix», 15.3.2). The walk refuses them («the name is declared more
  than once at this level; write (i)name»). Another matter; it only looked like this one.
- The author's sentence of 18 December on the kernel and its actors is about Threads and memory and is kept apart.

## Slice 1a, for fifth: `Thread` and `Message` in a TYPE position (23 Dec, late; accepted by Opus)

`worker :@Thread sys.thread(@Counter)` is the author's form, so a program writes `Thread` bare. **It is a NAME that
the language gives every program, looked for after the program's own names; the program's own name comes first,
like any other (Opus).** It denotes the description that the kernel's Thread records carry already (the one
`is_thread` reads); `Message` the generic one; «A Thread is admitted wherever a Message is required» (15.5) is a
row of admission; `sys.thread` answers `@Thread`.
**It is NOT put among the spellings of the closed set** (`types.lm2`, where `int` and `decimal` stand), which is
what I first proposed and now withdraw:
- a spelling of the closed set means its TYPE even inside a Structure of that name (the book's `math` example: `x
  :double` inside the branch named `double`), and at the head of a group it declares places (`int: a b`); so
  `Thread` there would take the name from every program, and `Thread` is one of the 54 common words;
- the author, 6 December: the closed set is of the primitive TYPEs, and structures are `lmx`; a Thread is a
  Structure;
- the book does not speak against «own name first»; it speaks for it: the grammar :188 «The structural grammar has
  no reserved names … Semantics determines a name's meaning», and :1089 «An ordinary user Structure with the same
  name retains its own paths».
So the language's own bare names are few and are the book's: `length` («globally available», 17.4), and now
`Thread` and `Message` as TYPEs. They are the last look of a bare name from a program; the kernel's hundred are
not among them. The kernel's Structure `Thread`, its group of methods, stays reached with a dot.

## The two roots arrive from the side of memory: sealing the kernel's part (24 Dec; on speed's question; D; nothing run)

speed seals the kernel's part of the graph so that the collector, which now runs at every turn's end, judges none
of it: the kernel's items are read with the arena's run open, into a chain that is never judged. Two things the
read makes besides the items.
**The rule of sealing, one for everything sealed:** nothing sealed is ever written, and nothing sealed holds the
only reference to something that is not sealed. The book's shape for it, 15.7: «An **eternal branch** is a sealed
branch … Its root has `parent = 0`; its contents and protected bindings are immutable»; «An initial module owned by
R0 can therefore have process-long storage». The kernel's sources stand under `immutable:` already.
- **(a) The root record: two, and that is right.** The sealed one is the KERNEL's root: it holds exactly the
  kernel's cells, has no parent, and is never written; the kernel is then one sealed tree. The mutable one is the
  PROGRAM's root, and the program's cells go into it alone. It is slice 5 of this page reached from the other
  side. Until slices 4 and 5 the program's root also lists the kernel's cells in front, so that today's lookups
  find what they find: those leading cells are the scaffolding of slice 1, in memory.
  To hold: `sys.toLmx` of a product gives the bytes it gives today; `parent` of a kernel Structure is the kernel's
  root; every place that takes «the root» says which (a Thread's graph is the program's).
- **(b) The rows of the names: sealed with the items and never written; a bind of a sealed address makes a new row
  in front, in the mutable chain** (the relation chains newest first). Rows left mutable, one for each cell of
  the kernel, would be judged at every collection, which is what the sealing is to spare. That the relation is not
  the kernel's graph is true (the author, 18 December) and says whose table it is, not where its bytes lie.
  Before it: the count speed has not made, how many binds of a sealed address happen over the programs and who
  makes them; and a case that after such a bind every lookup gives the new row.
- **What guards it:** the proof over some 430 programs that no kernel item is written is a proof, not a rule. The
  rule is `immutable`; one case is owed that a program's write to a place of the kernel is refused by it.

**The count (speed, on j172; his run, not mine):** 455 programs write no kernel item. Binds of a kernel address after
the start: 27 055, in 11 programs, all of them translating at run time; one caller, `WalkText
arena_slot_to_lmx\item`, which wraps a slot's value in a throwaway Structure and binds the value's own name to it
again, a write that changes nothing. A fault, being mended (bind only the copy), then counted again. If the count
is then zero, no path of its own is built for «a bind of a sealed address»: the relation's ordinary add of a row in
front serves, and the count stays as a check so that a new binder is seen.
**After the mend (speed, main 20e92a76a; his run):** binds of a kernel address after the start 0, kernel writes 0, on
the 11 programs that had them; all pass, generations equal. No path of its own for a bind of a sealed address. A
program that writes `Platform\thread_stack\bytes` is refused at translation, exit 11, «the place is immutable:
nothing writes it». Left to check (mine, asked of speed): the four names of the kernel's root that do not stand
under `immutable:` (`prototype`, `layout`, `sys`, `tls`): whether they hold a place a program can write, and
whether they are in the sealed chain.
**Closed (speed, from the sources of today and one run; not mine):** all four stand under `immutable:` today
(atomic_doors.lm2 `prototype`, layout.lm2 `layout`, sys.lm2 `sys`, thread_tls.lm2 `tls`), so my «96 under
`immutable:` and four not» of 23 December no longer holds: every kernel name of the root is under the word. Only
`tls` holds places with a value, and a program that writes `tls\lmx_stack_low` is refused at translation, exit 11,
«the place is immutable». No kernel name has a place a program can write; the sealing rests on the rule.

## Sealing changes where the bytes lie, not what the graph is (24 Dec; a correction of mine; D; nothing run)

speed's fact: the Writer does not nest whatever a cell holds. It decides by `parent` (writer.lm2 ~:247: a Structure
whose parent is not the list being written is written as a mention; ~:662-700: a path climbs `parent` to the root
and fails where it does not reach it). That is the design of SHARED-REFERENCES, and I had forgotten it when I told
speed «`parent` of a kernel Structure is the kernel's root» and «toLmx gives today's bytes» in one breath: with the
kernel's cells under another root, `sys.toLmx` would mention them and find no paths.
**Withdrawn, mine:** the second root as a part of the sealing. **The sealing is a matter of memory:** it changes in
which chain the bytes of the kernel's items lie, and nothing that a program or a tool can see. So in this step:
- ONE root, as today. Its record and its list of cells are mutable (the program's cells are added to it); the
  kernel's items are sealed; `parent` of a kernel cell is that one root, as today.
- No change in the Writer. A place in it that knows «the kernel's root» would be a rule for one kind of place in a
  general tool, built for scaffolding.
- The rule of sealing holds: the root's list points at sealed items (mutable to sealed); a sealed item's `parent`
  points at the root, which lives as long as its Thread and is held by the arena, so it is never the only
  reference; nothing sealed is written after it is built.
- No record of a kernel root, so nothing new for the collector to mark.
**The second root is slice 5 of this page, a slice of its own,** with its own decisions: `parent` of the kernel's
Structures, where a walk up from a kernel method stops, and what `sys.toLmx` of a program prints. On the last the
author has spoken (22 December, on a text that prints only a part: «а почему он еще википедию не печатает? Для
какой цели ему печатать еще и то что уже напечатано????»): the kernel's text is printed already, so a program's text
would name the kernel's Structures and not print them. That is for the page of slice 5, not for now.
**Taken by speed:** one root, no second record, no Writer change; of his first build only the count of the kernel's
cells stays (the arena's `kernel_end`, set after `components`), which the seal needs. His finding: the collector
does not yet stop at a sealed record: `state_chunk\find` answers 0 for one, and the walk of the name rows takes 0
for a failure (collection.lm2). **Mine, to him:** «sealed» and «not found» must not share the answer 0: one question
before the look, «is this address sealed», with its own answer; `find`'s 0 stays the failure it is; and a case that
an address in neither chain still fails the collection.

## Done (fifth, 24 December)

The slices are done and on main through join182. What holds now, for the plan and for the authors of examples:

**A program's text sees bare:** its own names; `layout` (`import: @layout`), `sys`, the language's words at the root (`tls`, `prototype`, `include`, `import`,
`end`, `os`, `external`) and the modifiers (`const`, `context`, `required`, `immutable`, `independent`, `uninit`); and `Thread`, `Message` as names the language
gives (mac's thread_names). A program's own name always wins over any of these but the words themselves.
**Every other kernel Structure** is reached by the dot: `Platform.text_code\line`, `Memory.left_right_count\compare`, also under `os:` branches, or after
`import: K.*`. A bare kernel name is «the name is not declared» (11), in a call, a path and a TYPE. A kernel place under `immutable` is not written (11).
**What is still kernel code, names bare:** the cases of `tests/` with an entry (`packages: test`), a library's own tests (`packages:` with the library), the
second build of a `two:` case of `tests/`. **A program:** `programs/`, the examples, a file with its own root lines, the tool's start line.
**Not by the dot:** a computed first step (`K\(choose(T))\x`): inside the library or the kernel only, where the source is included (LMX_semantics :2150,
LMX_grammar :1093); a program calls the operator or method and the choice is made within.

## After the seal: what a collection still pays, and no barrier now (24 Dec; on speed's half page; D; nothing run)

speed (dev/k3-work/speed/NEW-ONLY-20261224.md, 0471be15c; his counts): over 400 turns, 24.6 writes a turn into
older memory and none of them puts a newer address there (the control seen 400 of 400); the mutable part is about
156 KB; a turn still pays 3.5 ms. The profile after the split: the arena's page index entered for every chunk, the
sealed ones too (`pages_chunk_enter` 6 %, `page_mask slot` 11 %, chunk probe 7 %), and the program's name table
rebuilt (12 % + 11 %). His proposal: measure that first; no write barrier now.
**Agreed (D).** A barrier is a price in every compiled `:=` of an address, paid by all programs for a gain not
shown; the author's order is the collector at the end of a turn on the graph that is there (21 December), and his
rule for a gain is to measure it first.
**The line for the measure:** what a collection does may grow with what the turn made and freed, at most with the
mutable part; a part that grows with the kernel, or with a table the turn did not touch, is the fault to find.
Two places by that line: the page index is asked about sealed chunks, where the seal's own question should answer
before any index is entered; and the name table is REBUILT, where the rows of the addresses that were freed are
all that must go (a freed address must lose its row before it is given out again, nothing more).
**Beside it, not for now:** the author, 18 December, has the table of names only in the tools' Threads («ТАБЛИЦА
ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx»); a program that carries one through every collection carries what its
native part does not use. That is the start's shape (who builds the graph, in whose arena), a matter of its own.

## A name's row lives as long as its record, not as long as its chunk (24 Dec; on speed's finding; D; nothing run)

speed (dev/k3-work/speed/growth/README.md, dc6483af7; his measure over mac-opus's kept.lm2): the program's name rows
grow about 8 a step, 1 206 to 4 687 over 540 steps, with the records alive flat; a step with its collection goes
from 7-11 ms to 26-38 ms. A row is dropped only when the whole CHUNK of its key dies, so the rows of dead records
in living chunks stay, and are walked and indexed again every time.
**The book has the rule (15.x, html/LMX_semantics.en.md:2911):** «A value remains live while reachable from the
Message root, active arguments, retained places, results, continuations or explicitly retained references …
A name's presence in the index alone does not retain the value.»
**So (a), speed's own leaning:** after marking, a row whose key record was not reached is dropped, and nothing is
kept alive through a row. Where a row's value can reach nothing (a spelling) one pass does it; the loop «until
nothing new» is the general form and stays, so that no kind of value is a case of its own.
**Not (b)** (rows die with their chunk, the walk skips the rows of older turns): the index goes on growing with
what the turn did not touch, and the table gets two chains by age.
**What must be shown with it:** no row of a reached record is ever dropped (`sys.toLmx` of every program of the
acceptance byte for byte); and a count, kept as a check, of lookups that ask for an address whose row (a) has
dropped: 0. A hidden holder of a dead record's address would show there, where today it reads a row left by luck.
**Not now:** the bytes of dead records in living chunks (about 1 KB a step, never given back). Records do not move
(3.1), so that is a matter of reusing room inside a chunk, and nobody has measured it as a cost.
**Written by speed, main 4f6436ca4 (his runs, not mine):** over kept.lm2 the rows stay flat at 558 and a step with its
collection is 3-4 ms (it was 26-38 ms at the end of the run); lookups that ask for an address whose row was dropped:
0, with 4 847 rows dropped in kept, 270 in post_form, 338 in post_named, and the control seen; kept.lm2's live counts
and answers unchanged. The acceptance: 567 cases pass in his tree; 19 did not run for files his tree lacks. A
byte-for-byte compare of `sys.toLmx` against the old tool was not made separately; the cases that print it pass.
Owed: the 19 cases in a whole tree.
**The count over the whole acceptance (speed, join190, 555 programs; haiku ran it):** 44 programs drop rows; 7 that
post seemed to ask for dropped ones, and all of those asks were at addresses already given out again to new
records (his counter never forgot a dropped address); with that mended all 7 ask 0, the control seen. So no holder
of a dead record's address: the count is 0.

**One allocation for a name's row with its key and next (speed's question by Opus's word, 24 December; D).** The
binding of a name to an address is 30 % of the Reader at a start (10 % its own): three allocations for each new
address, the row and two pointer records. Yes to one allocation, if: each of the three stays a whole record with
its own prefix and length, back to back; the three have ONE lifetime, shown by the code on every path (a dropped
row, a collection, the append at a join, the seal, a transfer), and no path replaces key or next by a new record;
the block is freed when the row is dead and the collector never frees the other two alone; the kernel's C differs
only there and the counts of rows, `pair` and the collector's cases are the same, with the allocations and the
Reader's share measured before and after.

## One row for the cells of many instances (26 Dec; speed, by Opus's word; D, mine; nothing run)

speed: each cell of each instance of `[n]Model` has its own row of «address → name», 80 bytes, the values 16-24;
for `Node {value next}` 160 of 256 bytes an instance are rows that repeat the Model's names. He reorders now
(records first, rows after: list 16.0 → 8.9 s, tree 18.3 → 8.3; his runs). The question: may one row stand for
the Model's cell and serve every instance?

**Read:** semantics 13.7 (html/LMX_semantics.en.md :2405-2413) «A system method can obtain a name from a known
value address through the value-address-to-name table of the arena that holds the value»; «If two slots hold the
same address, the name table returns the same name for both»; «the write registers no separate slot name»; :2451;
docs/DECISIONS.md #names-in-the-address-table (7 Dec: names are not in the nodes of the graph) and
#name-goes-with-the-record (25 Dec); names.lm2 :1-12 («The key is the value address … never the address or index
of a storage slot»); arrays.lm2 :484-517 (`instance_owner_to_ref_lmx\made`: every record of the Model copied, a
row bound for each with the Model's spelling); interpreter.lm2 :3295 (a second maker of the same instance).

**Ruled: yes, and it changes no rule.** The book and the two decisions fix the RELATION: which name the table
answers for a value address. How many rows hold the relation is the kernel's own matter. The spelling is shared
already; a row that answers for many addresses is still a row of the one table.

**What the rule does forbid.** His formula «cell → its instance → the Model → the same position» is right only
when «cell» is the value record's address and «position» is where that record was MADE. A lookup that goes by
the slot — instance, index in its storage, the Model's name at that index — is the model the author refused on
25 December: after `slots[0] := @other` the slot answers `other`'s name, and the record that left keeps its own.
And of his two ways («the cell, or the table, must lead to instance and position») only the table: a mark in the
record that leads to its name is a name kept in the node (#names-in-the-address-table; WALK-NOTES, place 3).

**The answers that must stay, each a row of the check:**
1. `sys.toLmx` of an Array of instances, byte for byte.
2. A raw store into an instance's slot (`slots[k] := @other`): the slot answers `other`'s name; a record moved
   to another slot or another instance keeps its name.
3. A new name for one instance's field: that record only; the exact row, being newer, outranks the shared one.
4. A new name for the Model's field after instances are made: the instances keep theirs (they are copies «with
   their values and their names»). So the shared row holds the names as they were at the making, not a link to
   the Model's cells.
5. The step by name at run through a place of unknown Structure, the occurrence number of a repeated name,
   `graph.names`: all through the one lookup, none by position.
6. A collection: the shared row goes when none of its records is reached and holds none alive («A name's
   presence in the index alone does not retain the value»); an address given out again never falls under an old
   shared row. A revert cuts it by its age as any row.
7. A copy into another arena (graph_transfer.lm2 :606, exchange, a Message): the copy is named there.
8. Every walker of the rows knows the new form: checkpoint.lm2, collection.lm2 :373-389, ownership.lm2 :234,
   stub.lm2 :209-225, the tables of names.lm2 and its `verify`.
9. Both makers of an instance go the same way, or the interpreter's copy (:3295) goes.

**Order (his to measure).** After the reorder: what share of the time and of the bytes the rows still take.
Then two roads: a shorter row (a row need not be an 80-byte Structure; no lookup changes, no case above arises),
or the shared row. The second only if the first does not give it. The author's measure is time, not bytes
(26 Dec, on the Arrays: «это мелочи, потому что нативный код должен работать быстро»).
**Not ruled:** the form of the shared row (a range of addresses made in one piece, or another): his.
