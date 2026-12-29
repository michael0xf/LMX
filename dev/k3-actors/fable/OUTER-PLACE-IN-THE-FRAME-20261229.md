# The outer place of a compiled method: nothing is written into the clean graph for a copy (fable_pc, 29 December 2026; the form is in the last section)

**State: the author's words, the facts, and THE FORM (last section; D, mine; nothing run by me). My
form of the same day («the ready resolution kept in the steps of every written path of the clean graph», WALK-NOTES 122,
+2.26 MB) is WITHDRAWN; speed and fifth do not start by it.**

## The author's words (29 December 2026, my chat, word for word, in order)

1. To my «a compiled method finds an outer place by the number of the ancestor's cell; because of that merge and the
   making of an actor must keep every empty position of the ancestors' copies»: «кому обязаны? Зачем?»
2. To my explanation (the number is in the machine code, the machine code is one for all copies, so the copier makes
   every position of the ancestor in the copy): «merge и создание актора никак не меняют чистый граф!!! Это операции
   кадра».
3. «И уже созданный в кадре актор уходит со своим новым чистым графом -- то есть кадр создал отдельный чистый граф. Им
   может быть актор или message».

4. «Ну а как иначе? Как вы можете создать письмо или актор которые не уходят никуда и которыми прирастает исходная
   структура????? Это же абсурд!!!»
5. «В машинном смысле письмо уходит в почту и потом удаляется после отсылки, а актор это новый поток. Разумеется ими
   чистый граф создателя не прирастает в итоге!!»
6. «Ещё в сотый раз повторяю: _из кадра ничего не уходит в чистый граф без явного присваивания_ !!!!»
7. «Только "\" открывает ворота в чистый граф»
8. «Если вы создали актор и явно присвоили его своему графу то получите многопоточные эффекты, ничего этого мы не
   отслеживаем и не запрещаем.»

Earlier words that stand: 24 December, of a written path: «Путь не должен никуда уходить. Путь остается как есть»; of
copy, merge, import: «Разумеется это только кадр! Граф лежит как написан только без форматирования!! И все остальные:
merge, import это только кадр!»; 29 December, to Opus: «Копировщик merge должен трогать только используемую в указанной
структуре часть дерева, вы же ничего не отслеживаете вообще -- это баг»; 25 December: only the frame and the graph.

## What follows from them (the frame of the design)

- The clean graph a program was built from is changed by neither `merge` nor the making of an actor. Nothing is added
  to it for their sake: no resolved step in its paths, no table beside them.
- The result of a `merge` inside one Thread lives in the frame.
- An actor or a message that the frame creates leaves with a NEW, separate clean graph that the frame built. It holds
  the used part and nothing else, and from then on its owner works with that graph only.
- So the question is asked inside the new graph and the frame: how the one machine code of a method, shared by every
  copy, reaches its outer places in a graph that holds only the used part.

- A letter is built in the frame, goes to the mail and is removed after it is sent; an actor is a new thread with its
  own graph. The creator's clean graph grows by neither. Nothing leaves a frame for the clean graph without an explicit
  assignment, and the gate into the graph is `\`. A program that assigns a created actor into its own graph gets the
  effects of several threads; the kernel neither tracks nor forbids it.
- **Asked of finder, by reading the kernel (through Opus):** where a letter lies before and after it is sent; what the
  making of a Thread writes into the creator's arena and graph; where the copies of a merge lie and what they are tied
  to; every place that writes into a record of the graph with no assignment of the program. Whatever breaks sentences
  5–7 is a fault of the kernel.
- **A place to come back to, not asked now:** the book says since 26 December, by his words of 25 December, that the
  graph is written in three ways (a path that begins with `\`, an index, the lexical environment where the first name
  is not declared in the frame). Sentence 7 names one gate. Not changed; raised only if a design turns on it.

**Facts received (speed, 29 December; his reading, counts by spelling):** paths whose first name is not local — static
root-level Structure / through import or include / neither: kernel 23 833 / 231 / 0, libraries 252 / 473 / 0, Commander
6 700 / 339 / 3; so about 1 000 of ~97 000 are not static, mostly the libraries' imports. The ways compiled code reaches
outside its Structure, with the writers and the C lines: dev/k3-work/speed/path-step/ACCESS-WAYS.md (the climb with a
cell number; the handed graph pointer; hidden formals; a place held by a local at the head; an owner's active frame; a
piece's context). **The share of each way, static places in the kernel's generation-3 C (speed, not runtime):** hidden formals 580, climbs by a cell number 172 chains (428 `up()`), a local at the head 2, held frames 0, pieces 0 — about three quarters go by hidden formals already, one quarter by the climb. Still to come: the distinct outer places a method uses (finder is counting).

## What was wrong in my form

It answered a need of the copies by writing into the source: 70 437 paths of the kernel's graph would each get a
resolved step. It rested on semantics 13.1 «An ordinary step holds a ready pointer… The graph has no parallel table of
paths», a sentence of the redaction of 14 December (3ac52c293), not a word of his. And it called the copies' need a
duty of `merge` («must keep the empty positions»): the duty was to our own machine code, which has the number of the
ancestor's cell compiled in.

## The fact today (plan item 66; not measured by me)

A compiled method reads an outer place as «climb to the ancestor, take cell N»; N is compiled in. The copier therefore
makes every position of the ancestor in the copy, the unused ones empty: with 750 names in a root about 12 KB a copy;
the root of a program holds about 760 references to the kernel (T1).

## Owed before the form is written

1. finder: his own words on what `merge` copies (lexical chains, ancestors, the used part) and on what a step of a path
   holds, through the history of LMX_blog, provenance/semantics-sources and DECISIONS; and where 14.3.3 «Merge copies the
   complete used graph, including required references and lexical chains to a zero parent» and 13.1 came from.
2. speed: the counts he already makes (the static prefix of a path, the computed steps, the paths whose first name is
   not static), and how many distinct outer places one method uses (the mean and the largest).
3. fifth or speed, by reading the translator: every way compiled code reaches a place outside its own Structure today
   (the climb with a cell number, a pointer kept in the frame, a context chain), with the lines.
4. Astra's copier for 233 as it stands: what the new graph of a made actor holds for an ancestor.

**The measure the form must meet (his, 28 December):** every decision of the kernel at its cheapest in bytes and in
instructions, the cost stated; nothing in the arena without a sentence of the books.

## The fact that points at the form (speed, 29 December; the kernel's generation-3 C, by reading)

Of the 172 climbs by a cell number, **164 only fetch the callee's own graph** — the first actual of a call of a method
of another module — and hand it over: no data is read, it is the code's identity. 8 read a value of a root place
(Tool launch_run). Writes: 0. Entries from outside compiled code: 0. The other outer accesses (580) already come as
hidden formals: at the outermost caller they are the owner's own locals passed by address, with no climb and no
lookup.

So the cell numbers of the root — the 760 references a program's root keeps to the kernel, and the empty positions a
copy must keep in the ancestors — serve the handing of a graph pointer from caller to callee, not the reading of data.

**The form I mean to write, if the next count agrees (asked of speed: what each method does with its `lm0_graph`):**
the translator marks a method «needs its graph» only when its body, or a body it calls, reads or writes a place
through it or hands it to the kernel as a value. For every other method the first actual is neither computed nor
passed. Then the climbs go (428 `up()` and 150 indexed reads in the kernel's C), the root of a copy needs no cell for a
module whose methods are only called, a copy keeps what is used, and NOTHING is added to the clean graph: the mark is
a fact of the translation, kept with the machine code. Outer data go on as hidden formals. To be checked before the
page: calls through a pointer with a signature, pieces, the interpreter's thunks, and a made actor entered by a letter.

**The kernel read against his sentences 5–7 (finder's tables, closed):** nothing writes into the creator's clean graph;
see BOOK-EDITS-JUDGED-20261229.md, section Q. Found beside it: the collector is skipped at endturn in two cases.

## THE FORM (29 December, after speed's second count; D, mine; nothing run by me)

**The count (speed, the kernel's generation-3 C):** 48 compiled methods receive `lm0_graph`. 5 do nothing with it, 41
only hand a graph on to a callee, 2 read a place through it (the Tool), none hands it to the kernel as a value. By the
closure over the calls 3 of the 48 need it.

**F1. «Needs its graph» is a fact of the translation.** A method needs its graph when its body reads or writes a place
through its graph pointer, or hands the graph to the kernel as a value, or calls a method that needs its own graph and
reaches it from this one's. The translator computes the mark over the calls of the unit and keeps it where the shape
of the method is kept today (the letter G of the shape key). It is no record of the graph: the clean graph, its paths
and its steps stay as written.

**F2. A method without the mark is called without the graph.** The first actual is neither computed nor passed: the
climb with the cell numbers is not written. The outer data go on as hidden formals (580 places today), which at the
outermost caller are the owner's own locals passed by address.

**F3. A call through a pointer with a signature always passes the graph.** The caller cannot know the callee, so the
need is a property of the signature: a method whose address is taken for a signature is compiled with G and ignores
it if its body does not use it. The price falls on indirect calls only. Thunks and SLJIT build by the same key.

**F4. The copier reads the same mark.** For a `merge`, an instance or a made actor: if no method of the copied
Structure needs its graph and climbs above the Structure, the copy has parent 0 and no ancestor is copied at all
(WALK-NOTES section 115). Where a method does climb, the positions it uses are kept as today; that case is now
counted, not the rule. This is his «Копировщик merge должен трогать только используемую в указанной структуре часть
дерева» made true by the code that is used, with nothing written into the source.

**F5. The kernel's marks are fixed at its build; a program reads them** from the kernel's table in the product, as it
reads the shapes.

**Price.** Bytes in the graph: 0. Bytes of machine code: fewer (428 `up()` calls and 150 indexed reads of the kernel's
C go with the 45 methods). Instructions: speed's ESTIMATE is 40–70 saved a call of such a method under TinyCC; to be
measured. The translator: one pass over the calls of a unit for the closure.

**Judges, in this order.**
1. Before any code: the same two counts for Mix and for Commander (the kernel's shares may not hold where a program
   keeps data in its ancestors). If the closure there is large, F4's rare case is not rare and I look again.
2. The generations stay equal (2 = 3), and the acceptance table gives the same answers on both roads.
3. In the kernel's C: `up()` calls from 428 down to those of the methods that keep the mark.
4. T1: the references a program's root keeps to the kernel, from about 760 to the modules whose methods need a graph.
5. Plan 66's judge: the bytes and the instructions of a `merge` do not depend on the names its model does not use.
6. Instructions a call, measured, beside the estimate.

**Who.** The translator's side: speed (slice 1: the mark and the direct calls inside the kernel; slice 2: signatures,
thunks, SLJIT). T1: fifth. The copier (F4): Astra, with the copier she writes for 233. The counts of judge 1: finder
with speed's `shares.py`.

**What this does not touch.** No form of the language, no sentence of the books. Semantics 13.1 («an ordinary step
holds a ready pointer») and 14.3.3 («lexical chains to a zero parent») are sentences of the redaction; mac-opus brings
their source and his words (plan item 69, chapters 13 and 14), and they are judged there, not here.

## F4 WITHDRAWN AS WRITTEN; the second consumer and the second step (29 December, after Opus's and fifth's reading)

**What I missed.** The positions of the root and of the ancestors are kept for TWO consumers. The first is the cell
numbers in the machine code: F1–F3 take it away. The second is the finding of names by the translator and the
interpreter: the kernel's names are found by the cells of the root (fifth: the top level and 99 enumerations of the
root's cells, his Q1 turns through `unit_root`), and «a method of the kernel / of the system» is answered by a cell
number (below `kernel_end` / `system_end`). The form does not touch it.

**So:** F4 does not hold as written. Its condition («no method needs its graph») was asked of compiled methods, and a
copy must stay readable for both roads: a method of the copy may be interpreted later (`sys.translate` at run time,
the debugger, a letter to a Thread whose body is interpreted). The copier is NOT changed by this form; Astra leaves it
as it is. Judges 4 and 5 leave this form: T1 stays as built, and the bytes of a `merge` wait for the second step.
F1–F3 and F5 stand: they take the cell numbers out of the machine code and save instructions.

**Judge 2 gets a row (Opus's):** a copy made by a compiled program, its method then interpreted, reads an outer name.

**F6, the second step — NO FORM YET.** The kernel's names are found behind the root, by the chain of contexts the
arena already carries (fifth's «the cells of the program and the cells of the root behind»), not by references in
every root. Only then does a program's root stop holding 760 references to the kernel and a copy stop keeping the
empty positions of its ancestors: his «Копировщик merge должен трогать только используемую в указанной структуре
часть дерева» is met by F1–F3 and F6 together, not by the mark alone. Asked of fifth before any form: every place that
reads a level by enumerating the cells of the root or of the top level (what it looks for, on which road), every
place that answers «kernel / system» by a cell number (how else it could be answered), and which of them already go
through T1's pair of methods «the root of this cell as this unit sees it».

**Told to the author** (to his «вы это уберёте?»): yes, in two steps; the second has no form yet; my sentence «the
ancestors are not copied at all when the methods need nothing above» does not hold before it.

**The two sentences of the books, their origin (mac-finder, 29 December):** 13.1 «the whole path is one Structure
headed by `\`… an ordinary step holds a ready pointer… the graph has no parallel table of paths» came as a new
paragraph with 57ee70ed4b (14 December); 14.3.3 «Merge copies the complete used graph, including required references
and lexical chains to a zero parent» with 1103026c43 (3 December), unchanged since. His words by topic:
dev/k3-work/mac-finder/BOOK-WORDS-CH13-14-20261229.tsv; the sentences of the two chapters:
BOOK-SOURCES-CH13-14-20261229.tsv. Judged with chapters 13 and 14 of plan item 69.

## JUDGE 1 CAME: the mark is no base fix (speed, 29 December; ACCESS-WAYS.md «Judge 1»)

Methods that still need their graph by the closure: the kernel 3 of 48; Mix 24 of 92 (its own methods 21 of 44);
**Commander 1 145 of 1 268** — its methods read the state of their modules at the root, and its 5 475 climbs are data
reads. The mark frees the kernel and most of Mix and little of a program that keeps its state at the root.

**Ruled (D, mine):**
- F1–F3 and F5 are no longer ordered as a change of the base. They are a candidate of speed's circle, ranked by
  measured time like any other place, taken after 233 if they reach the top, with the judges of this page.
- **The page has NO form for the base question.** It is now stated rightly: a program reads an outer DATA place by a
  climb with cell numbers; the machine code is one for all copies; so a copy keeps the positions of the ancestors it
  reads. And the names of the kernel are found by the cells of the root (F6). Neither is solved here.
- Asked of speed before any design: the distinct outer data places read by a climb in Commander and in Mix (a unit, a
  method); which of their Structures are copied at run time and have a method that climbs, with the cells copied and
  the cells used; one outer read by a climb against one through a hidden formal, measured.

**What is certain and stays:** nothing is written into the clean graph for the sake of a copy; `merge`, the making of
an actor and a letter are of the frame; the kernel was read and writes nothing into the creator's graph. What is open
is only what a copy must carry so that the one machine code reads its outer data — and it may turn out that the used
positions are the right price for a program that keeps its state above.
