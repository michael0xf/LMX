# The program is taken into the graph the tool already has (fable_pc, 23 December 2026; for speed and Opus)

The second step of KERNEL-TRANSLATED-ONCE-20261223.md. Read: `dev/k3-work/speed/README.md` (312b11cc3);
`lmx-dev/kernel-3/tool-program.lm2`, `recipe.lm2`, `kernel/tool.lm2:405-432`; html/LMX_semantics.en.md 17.5.
**Nothing run.** What is mine is marked D; every «holds» below is to be shown by the proof, not taken from me.

**A mechanism the author did not name:** none. One consequence he should see: the tool replaces its own program in its
live graph by the program it translates.

## His words

- 21 Dec, to my question «обычную программу поднимает уже работающее ядро через fromLmx?»: «ну разумеется!».
- 20-21 Dec: the graph in memory «в любой момент пишется toLmx и подменяется fromLmx»; a graph is the same however
  it came to be in memory; compiled methods are a projection of its executable parts; the compiler takes only the
  clean graph and removes the old native implementation whole.
- 8 Dec, LMX_blog/2026-12-08-record-when-it-compiles.md:45: «конкретное дерево вызовов компилируется а не "все
  исходники"».
- 23 Dec: «Есть только чистый граф в памяти … НИКАКИХ ТЕНЕВЫХ И СТАРТОВЫХ ЧАСТЕЙ».
- The book, 17.5, stage 1: «the pure graph from source, or a supplied graph».

## The form (D)

**The short way is the general operation, not a faster special one: a running program takes a new text into its
graph and compiles a Structure of it.** The tool is such a program and its graph is the kernel's.
Its own program file is the code of the root and nothing else (`tool-program.lm2`: «its root is R0, no DATA … ONE
expression»). So the tool, asked for a program P with its own kernel: removes the code cells of its root, lets the
Reader and the Builder continue THE SAME root with the text of P (P's Structures become fields after the kernel's,
P's statements the code of the root), and asks `sys.compile` and `sys.toLmx` for the root, as today. The graph in
memory is then, cell for cell, what the long way builds from the joined text. One graph; no second; no part.
The tool's native code goes on running: it is the projection of a graph that has since been edited, which is the
ordinary state of a program between an edit and its compilation.

## 1. How the tool knows its graph is the clean one

It does not check at a run; it is a property of the kernel, proved once as a row of the acceptance:
**after a whole translation by the long way, `sys.toLmx` of the tool's OWN graph gives the bytes of its `lmx.lmx`.**
If a run wrote a place of the graph, the row fails and names what changed. speed can run this today, before anything
is built; it decides whether the step is open.
What a run does write is not the graph: names go to the arena's relation of names, TYPE descriptions to the tables
of the canonical arena, R0's locals to its frame. They are the same tables the long way fills in the same arena, so
P finds a kernel TYPE and adds its own beside it. **No arena of its own for P, and no «names that look through»:**
that would be a second graph with a rule of lookup between two (his 21 Dec: a Thread's graph is its own, nothing is
inherited). P is in the one graph and finds the kernel lexically, as fields of the same root.

## 2. What the C and the `.lmx` hold: the proof

Today's whole text, kernel and program. **Both products of both ways equal byte for byte, for every case of the
table and for the kernel itself**: `lmx.c` and `lmx.lmx`. The long way stays in the tool (3), so the proof is a
standing row and not a one-time comparison. If one byte differs, the Builder gives another graph when it continues a
root than when it reads one text: that is a fault of the Builder to be found, not a difference to be allowed.
Two things fall out and need no design: the second `toLmx` of the whole graph goes (Splice compared texts to know
the kernel's methods; now a method is the kernel's when its Structure was in the graph before P was read, told by
that fact and not by a comparison), and coder's driver asks that same one question.

## 3. A kernel under work, and the generations

**No comparison. The request says it.** A request that names kernel sources (`components:` of the recipe) builds a
kernel from them, by the long way, as today: that is what the generations do, and only they need it. A request
without them asks for P with the kernel of the tool that is asked. A hash of the sources kept somewhere to detect
«the same kernel» would be a record with a life of its own, and it would guard a state that should not arise: an old
translator joined with newer kernel sources is no product of any tree. The check of a change builds the generations
first and runs the cases with the tool it has just built; that stays the scripts' rule.

## 4. The interpreter and `sys.compile`

The same operation, so it is written once and not inside the tool: **«the Builder continues this owner with this
text»**, a method of the Builder beside the one that builds a root. The tool uses it with its root; a running
program that takes a new text uses it with the Structure it names, then calls it interpreted or asks
`sys.compile(@S)`; the interpreter's own rows build their programs by it. When the services are Threads it is the
ask of the fromLmx service, whose answer is published by the asker.

## Order

0. The row of (1), on today's tool. A «no» stops the step and comes to me with what changed.
1. The Builder's method of (4), proved by (2) on five unlike cases, then the table.
2. The tool's short way and the request of (3); Splice's text comparison and the second `toLmx` go.
Not here: the tool's own read of `lmx.lmx` at its start (22 %). It is the start of every program; the author's graph
tool (the graph built by compiled commands, with no parsing) is the right he gave for it, and a later measure.

## After speed's step 1 (42c0aa6f9: `Builder\arena_root_bytes_count_refusal\continued`; read, nothing run)

- **Corrected:** the tool's own program in its root is its comment cells and its code cell, not the code alone. The
  boundary is N of the line `text <length> <hash> <N>` in the tool's C, which Splice reads already: a fact the binary
  carries about its own text; nothing new is recorded.
- **The pass over the whole root:** the result is right (the graph of the two texts read as one: an earlier
  declaration that waits for a Model takes it when the text brings it; the book :221), the means is wider than the
  need. Only a declaration left waiting can change, so the whole pass goes over the new cells and the Builder's `owed`
  step alone over the old ones; another step joins it only if speed names one. The byte proof decides.
- **For the kernel's cells** a declaration that waits for a Model no kernel text brings would be taken by a
  program's Structure of that name, by the long way today too. To be counted in the tool's own graph; 0 expected, and
  then no kernel cell can be read differently because of a program's text.
- **The folders of P that are not the kernel** (`components: kernel test`): the request says what P is, its folders in
  order and its program file; `components:` stays the long way's word; the kernel is not told by a folder's name. The
  word for P's folders is Opus's (`sources:` is taken by a library's C files).
- **Step 0 ran, and it is YES** (speed, 23 Dec; not run by me): after a whole translation by the long way the tool's
  own graph written by `sys.toLmx` is its `lmx.lmx` byte for byte: the kernel's self-translation (products 2 and 3)
  and the cases data_rows, callback, running, layout_alias, signature_aliases. A refused translation ends before the
  probe's line, so that route is not shown.

## The simple parts (to pass down at once: haiku, helper)

- The count of the declarations the tool's own graph leaves waiting, with their list if it is not empty.
- The standing row of the proof: both ways for every case of the table, `lmx.c` and `lmx.lmx` compared byte for byte.
- The measure of the Builder's share before and after the narrower pass.
- The case of `continued` whose Builder fails after the new cells are in.
Not simple, speed's own: the narrower pass itself, the tool's short way, the request with `program:`.

## The checks of a build by the short way (23 Dec, on speed's question; nothing run)

The fact (speed): by the short way the program's graph continues the tool's graph, so it stands in the arena of the
tool's own Thread; the build's checks make the interpreter's Thread on the program's arena, an arena takes one owner,
and five cases end with 3. Two ways were offered: (a) the tool, being the owner, calls the interpreter itself; (b) a
fresh arena and a copy of the tool's graph (229 924 Structures, 384 540 names, 110 MB: the start's memory doubled).

**The author decided this on 18 December** (LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md):
- «выбор интерпретировать или запускать native делается на endturn … интерпретатор это сам отдельный L3 Thread (даже
  если он запускает много своих независимых дублей для кажого интерпретуемого актора) то очевидно он не может
  одновременно с native использовать тот же граф»;
- «если даже ветвь интерпретации передает свой thread в пользование интерпретатору …»;
- «интерпретатор это очевидно как минимум отдельный актор, если не набор акторов, и нативная откомпилированная часть
  не должна о нем ничего знать»; «НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО!!!!!! ЯДРО САМО ПОДЕЛЕНО НА АКТОРЫ!!!!».

So neither (a) nor (b). (a) is a call of the interpreter from the tool's native code inside the tool's Thread: native
code that knows the interpreter, on a graph that native code is using. (b) is a copy of a graph to get round an owner.
**The rule (his; the reading D, mine):** the checks are a TURN of the Thread that owns the graph, and that turn is run
by the interpreter; who runs a turn is chosen at the turn's boundary. By the long way the owner is a new Thread on the
program's fresh arena, as today. By the short way the owner is the tool's own Thread: it ends its turn when the
product is written, its next turn is the interpreter's (the checks), and the turn after that is native again and
reads the answer. One rule for both; the short way is not named in it.

It needs two things that are not written: the end of a turn from inside the tool (`sys.endturn`, slice 1 of the
`running` work) and the choice at the boundary of who runs the next turn of a Thread (the executor and the
interpreter). Until then the named refusal stands for the checks of a build by the short way; no silent turn to the
long way. The five cases are owed and listed, not counted as passed.

## fifth's plan for «who runs a Thread's next turn» (23 Dec, evening; read, nothing run)

The plan: one cell of the Thread's schedule record, 0 for native, written before the turn ends; at the boundary the
executor reads it and, where it is not 0, hands the turn to the Thread named there by a letter instead of starting
the body; that Thread runs the turn and answers; the cell is cleared. Taken. My answers to its two questions (D):
- **No resumption point**, by the book, 17.7: «The call does not return to its site and stores no continuation to
  resume there»; «If another turn is scheduled, it begins at the ordinary entry». A turn begins at the entry and
  reads from the Thread's own graph where it stands. The lent turn is a turn of the SAME Thread, so the verdict it
  writes is the Thread's own state.
- **The cell names a Thread, not a kind.** With a kind «native | interpreter» the executor would know that an
  interpreter exists. With a Thread it knows only that a turn may be lent; the tool finds the interpreter's Thread
  as it finds any service. What the lent turn runs (the checks, not the body) is said by the lender and carried by
  the letter; the executor does not read it.
- By the long way the same cell is written at the birth of the Thread on the program's arena: one path for both.

## Withdrawn in part: the program's names are not fields of the kernel's root (23 Dec, late)

Two sentences of «The form» and of section 1 above are withdrawn: «P's Structures become fields after the kernel's»
and «P is in the one graph and finds the kernel lexically, as fields of the same root». By them a program that
names its own Structure `Service` clashes with the kernel's; 100 names of the kernel are taken from every program.
The rule is the book's (the grammar :1087-1093) and the author's of 16 December: a program reaches the kernel by a
package with a dot, and its own names are its own. What stands of this page: the tool takes a text into the graph
it has and compiles it, with no second reading of the kernel. What changes: the text's root is its own. The whole
is in KERNEL-NAMES-AND-PROGRAM-NAMES-20261223.md. A kernel TEST, which is kernel code, still continues the kernel's
root, as this page has it.
