# The start of the tool: the Reader first, by numbers (fable_pc, 23 December 2026; for Opus and speed)

Asked by Opus. Numbers: speed, `dev/k3-work/speed/START-SPLIT-20261223.md` (5750a54a6; a loaded machine, shares of
samples, counts exact) and `START-COUNTS-20261223.md`. Sentences: finder, `dev/k3-work/finder/START-OF-A-BINARY.md`
(671fb6596). helper's measure of the graph tool on the kernel's whole graph is not in yet; section 3 waits for it.
**Nothing run by me.** What is mine is marked D.

**A mechanism the author did not name:** none. The page orders work that changes no form.

## His words

- 20 Dec, LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:40: «надо написать тулзу которая _принимает готовый
  LMX граф_!!! … и создает LMX код который уже строит точную копию исходного графа -- всё»; :22 «Применяется
  ограниченно, в ядре только длязапуска самого бинарника ядра … И надо отдельно указать что граф такой в памятии
  ничем не отличается от графа который пришел от fromLmx».
- 23 Dec, 2026-12-23-one-clean-graph-no-start-part.md:12 «Есть только чистый граф в памяти … НИКАКИХ ТЕНЕВЫХ И
  СТАРТОВЫХ ЧАСТЕЙ»; :24 «И не использовать эту тулзу в остальных общих случаях».
- 20 Dec, 2026-12-20-base-and-superstructure.md:6: «статическая копия графа это и есть сам LMX который нао чем-то
  из ядра развернуть».
- 18 Dec, 2026-12-18-names-only-in-tool-threads-native-default.md:11: «ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME NATIVE?????
  … ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx, А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3
  THREAD»; :17 «заведите одну единственную таблицу address->name в своем Thread и ВСЕ!».
- 16 Dec, 2026-12-16-graph-is-data-not-code.md:14: «теоретически это уровень сложности Turbo Pascal который
  собирался мгновенно 50 лет назад».

## 1. What one start costs (speed)

`lmx.lmx`: 3 208 317 bytes, 229 924 Structures, 384 540 names. One start: 4.1 s of user time on a loaded machine,
peak 108 MiB. The Reader and the rest 80 %, the Builder 20 %.

| what | share of the start | count |
| --- | ---: | --- |
| names: asked by address | 17.1 | 2 488 702 lookups, 6.5 for every name there is |
| names: bound | 8.9 | 384 540 binds, about 4 allocations and 92 bytes each |
| names: a spelling interned | 8.0 | 1 678 818 interns, fewer than 14 000 of them new |
| characters and tokens | 14.3 | 6 795 647 line-break tests for 3.2 million bytes |
| cells and records allocated | 10.1 | 2 923 647 allocations |
| dispatch over the elements of a line | 8.5 | |
| TYPE descriptions found or made | 6.4 | 8 484 473 `value_type_of` |
| expression lists, signs, fold | 6.4 | |
| libc and the rest | 9.8 | |

Memory: 110 MB asked of the arena, **69 MB of it the names relation**. Comments are 23 % of the bytes and their time
is below the noise. A small program afterwards asks 5 891 of the 384 540 names.

## 2. The decision: the Reader first (D)

**Opus's order stands: (2) the Reader, the Builder and the names made faster, then a new measure, and (1) the graph
tool only if the start is still above half a second.** Three reasons:
- it is the start of EVERY program, and his fence keeps the graph tool to the kernel's own binary (:22, :24);
- it changes no form, so every step has the simplest proof: the kernel's C and `lmx.lmx` byte for byte;
- **the table shows waste, not a slow design.** Half of the start is spent on work done several times over: a
  name asked six and a half times, a table of signs built 7 695 times, four allocations where one row would do.

The mends, in the order of their share; each a share of its own, measured after it:
1. **A name asked once.** 2 488 702 lookups by address for 384 540 names: the Reader and the Builder ask the name
   of the same cell again in every test of a word. One lookup, its answer handed down, words told by the address of
   the one spelling. The walk has the same disease (speed's page of causes: 121 million text compares).
2. **A name bound by one row.** Four allocations and 92 bytes for a name, and indexes grown 22 times, make 8.9 % of
   the time and 69 of 110 MB.
3. **The table of signs made once, not once per read.** `Reader…read` runs 7 695 times at a start (nested reads)
   and each makes the table anew: 44 % of all interns, 3.2 % of the start. It is the service's own data.
4. **Characters.** Two line-break tests for every byte of the text.
5. **`value_type_of`**, 8.5 million calls: a fact of a cell asked many times.
I expect a third to a half of the start from these; that is an expectation, speed's numbers will say.

## 3. The graph tool, when helper's numbers are in

What it could take away, by the table: the Reader's text work and the Builder's pass, at most some 57 % of the
start. It does NOT take away the binding of 384 540 names and the allocation of the cells: «граф такой в памятии
ничем не отличается». So by itself it is about a halving, and it costs a translation and a compilation of its own at
every build of the kernel, whose size is what helper measures. His sentence asks for LMX CODE that builds the copy
(:40); a form in tables is not asked for and not forbidden, and I propose none before the numbers.

## 4. Not to be tried, and one thing the numbers put to us

- No part of the graph and nothing built on demand (23 Dec). No stored image of the arena: the static copy of a
  graph is its LMX (20 Dec); that an image is a second stored form is my consequence, not his sentence.
- **The names.** A third of the time and two thirds of the memory of every start go to a relation that, by his
  18 Dec, only the services of fromLmx and toLmx use, in their own Threads, and that a compiled program does not
  need at run time. Today every product builds it whole in its own arena. The mends above make it cheaper; WHERE it
  lives is the division of the services into Threads, which is planned and is not opened by this page.

## The simple parts (to pass down at once: haiku, helper)

- A quiet-window measure of one start before the first mend and after each, by the same script.
- The proof of each mend: the kernel's C and `lmx.lmx` byte for byte, and the acceptance.
- helper's table of the graph tool on the kernel's whole graph (asked).
Not simple: the mends of the Reader, the Builder and the names themselves.

## A memo of a cell's kind, for the interpreter (24 Dec; Opus's proposal, put to me by speed; D; nothing run)

speed's measure: `Graph\cell_asked\fill` is 20 % of the interpreter, and 98.1 % of its asks would hit a memo. The
proposal: a small fixed memo in the arena inside `Printer\arena_place\field`, checked at each use by what the
answer depends on, holding nothing of its own; a build with it off gives the same C and text.
**It is an optimization and may be built** (the author, 20 December: «я не запрещал оптимизировать. Просто надо
различать зависимость и оптимизацию»). It is no shadow structure in his sense only while NOTHING can depend on it;
so the conditions are about making that unarguable, not trusted:
1. **The check covers every input of `fill`** (graph.lm2, `cell_asked`): the slot, its value, the TYPE word of the
   value (the first thing `kind` branches on: one load), the count of binds, the written head. Without the TYPE
   word a record changed in place, or another record at an address given out again, is a hit with an old answer.
2. **Emptied at every collection of its arena,** and when storage is released or adopted: an address can be given
   out again only after one, so no entry outlives the memory it describes.
3. **Plain words, not references:** the collector neither follows nor judges its entries; no transfer copies it;
   `sys.toLmx` never sees it.
4. **The proof is where the hits are.** «The same C with it off» proves the tool's own run. The 98 % are the
   interpreter's: over its cases (the Door's, kept.lm2, the interpreted cases of the acceptance) every hit is also
   computed the long way and compared, once, mismatches 0; and that compare stays as a switch for a check.
Told to the author as a fact, one line.
**As speed wrote it (his report; the check still running):** the TYPE word of the value is in the check; the table
is emptied in `Names forget`, which every collection, revert and join comes to, and is freed with the arena; the
compare of every hit with the long way is a script that patches a product's C (`speed/memo/check.py`), not code of
the kernel. First build: generations equal; the tool with the memo switched off gives the same C and text apart
from its hash line. Owed: the count of mismatches over the interpreter's cases and kept.lm2.
**The count (speed, main ed0456ed0, in his folder; his run):** 0 mismatches in 9.4 million hits over the interpreted
loop, kept.lm2, the interpreter's and the Door's cases, the control seen; the loop 31 % faster; nothing had to be
widened beyond the four conditions.

**The memo moves to the asker's arena (speed, 24 December; my answer, D).** The table stands in the arena of the
running Thread that asks, not in the arena read; an entry also carries the read arena's address, its serial and its
binds. Accepted, with two provisos: (1) every collection of an arena steps its binds, whether or not it dropped a
name's row (the danger is an address given out again, which does not depend on names); (2) the serial must have a
source that is no word written by two OS threads (no lock, no C threading; TinyCC's atomics are not ours): if there
is none, an entry is kept only for the asker's own arena and for the canonical one, which is never freed. Unchanged:
plain words, the asker's own collection empties its table, no transfer copies it, `sys.toLmx` never sees it, only the
arena's own Thread writes its table; the memo reads the binds only of arenas whose cells the Thread reads in that
turn anyway.
**As laid (speed, main 4d502f40c):** the canonical arena is asked through the table of the running Thread; a
non-canonical arena's own table is used at one load, with no question of which Thread reads (asking at every field
cost 1.1 G calls a translation). The assumption is to be worded as the rule of turns, not as «its own Thread alone»:
a non-canonical arena has one worker at a time (15.5.1), its own Thread or the one it handed the arena to with the
turn (the interpreter on the tool's short way reads the lender's arena through `field`, lawfully); that worker
writes the table. A second worker in an arena whose owner goes on working is a fault of the route, not something
the memo guards against.
