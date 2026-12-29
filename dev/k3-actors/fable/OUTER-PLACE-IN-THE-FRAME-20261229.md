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

## The author's question, and the direction it gives (29 December, my chat)

To my «a compiled method fetches … by the cell numbers of the ancestors»: «а почему по номерам а не по адресам?»

My answer to him: the machine code of a method is one for every copy of its Structure and for every actor, and the
address of an outer place differs in each and is known only at run time; what the shared code can hold is the route
(«two steps up from my graph, cell N»). A read by an address is possible where the address is handed in — the kernel
does so at 580 places; the climb is left where nobody up the chain of calls holds the address (state of a module at
the root, read from anywhere: nearly all of Commander).

**The direction for the form (not written; waits for speed's numbers):** addresses, not numbers — at the entry into
compiled code (the start of a turn, a letter's handler) the addresses of the outer places the code reads are found
once and handed down as parameters. Then no cell number of an ancestor stands in the machine code for a data read,
and a copy keeps no position for its sake. The price is the finding at every entry: the count of distinct outer
places a program reads decides whether it is cheap. F6 (the kernel's names found by the cells of the root) is a
separate step.

## HIS WORDS THAT TURN THE PAGE: the graph holds addresses (29 December, my chat)

- To my answer on numbers and addresses: «Адрес это просто смещение».
- To my «the steps of a written path in the clean graph are the written names» (which I had just put into 13.1):
  «нет, именами мы не пользуемся, при построении графа нам уже известны и адреса которые не меняются за время жизни,
  и смещения».

**What follows.** The graph holds addresses; a name lives only in the table address → name. 13.1 «An ordinary step
holds a ready pointer» is his design and returns to the book. «A cell number» against «an address» was a false
opposition of mine: a cell number is an offset, and the question is only «an offset from what».

**Where the kernel deviates (read on 232, not run):** the steps of written paths hold written names; the interpreter
finds a step by its name at execution (interpreter.lm2 :902); compiled code walks the chain of parents by offsets at
every access, where the builder knew the address. The empty positions of the ancestors in a copy and the root's
references to the kernel are consequences of this, not a price of the language.

**What this does to the earlier sections of this page.** The form I withdrew («the ready resolution in the steps of a
written path») was wrong in its reason and in its account — I had it ADD a resolved step beside the name for the sake
of copies, and called it a duty of `merge`. By his words the BUILDER writes the address into the step when it builds
the graph; a copier (merge, a made actor, a letter) builds a new graph and maps that address by its one map, like
every other reference (14.3.3). Nothing is written into a clean graph for a frame operation. The mark of F1–F3 and
«addresses found at the entry» are no longer the direction.

**NO FORM YET. Numbers first (asked of speed, with finder):** what a step of a written path holds today, in bytes,
and what it would hold with the address in place of the name (the count of 70 437 paths and +2.26 MB was for a
resolved step BESIDE the name); who reads a step's name today, and whether the table address → name answers each of
them; the steps that cannot hold an address at the building (a computed step, a first name that comes by an import,
a name of a frame) and what they hold.

## AN OFFSET IS C'S OFFSET; the unknown cases have the table of correspondences (his words, 29 December, later)

- «В общем структура определяется смещениями, для заранее неизвестных случаев у нас была таблица соответствий, то
  есть эта задача решаемая».
- To my «an offset from what: the start of the graph's arena, or inside the Structure's own storage?»: «ответь мне
  что означает смещение в структурах Си?» As in C: the offset of a field from the start of its own Structure, the same
  for every instance; the address is the instance plus the offset.
- 12 October 2026 (quotes.tsv row 67; the question was about carrying `Later.native` in `merge(Model; Later)`): «мы
  делали таблицы соответствия адресов для каждого такого implements=true».

**So, correcting the section above:** compiled code that goes instance + offset, step by step up the parents, is no
deviation of the kernel: it is C's addressing, and one machine code serves every instance of the same layout. The
deviation left is the names: the steps of written paths hold names and the interpreter looks a step up by its name.
A copy of the same layout is read by the same offsets. Where the layout is not the one the code was built for — a
Structure admitted by `implements`, a copy that holds only the used part — the table of correspondences answers.

**Before any form:** finder searches where that table was specified and written (the old kernels, the drafts, the
whole journal): dev/k3-work/finder/CORRESPONDENCE-TABLE-20261229.tsv. Then speed's numbers on the steps. The question
the form must answer is narrow: a copy that keeps only the used part — does it keep the layout (positions with nothing
behind the unused ones, as today) or get a table of correspondences, and what each costs in bytes and loads.

**The first number for «the address in the step» (speed, dev/k3-work/speed/path-step/ADDRESS-IN-STEP.md; by reading,
an upper bound):** a step of a written path costs 32 bytes today — the cell 8, the record of the `name` atom 8, its
row in the table 16. With the address in the cell it costs 8: 24 bytes less a step, about 2.65 MB less over the
kernel's 110 599 steps. So by his design the graph gets SMALLER, where my withdrawn form (a resolved step beside the
name) added 2.26 MB. For compiled code a read through the step's record is about 2·depth + 3 loads against 9–12 of
today's climb: not clearly cheaper (his ESTIMATE). Still to come: who reads a step's name, and the steps that cannot
take an address at the building (finder).

## THE RULE (the author, 29 December, his last word on it): F1–F6 are withdrawn whole

«В общем граф это просто очень большая структура и все, никакой проблемы там нет. Кроме вашего умения
программировать. Компилируемый нативный код строится от статичной структуры. То есть он знает смещения и адрес этой
структуры. Всё. У нас обговорено что мутаций он не видит до новой компиляции. То же самое sljit. Больше ничего не
нужно, все остальное это ваши ограничения».

- The graph is one big structure. Native code — the translator's C and SLJIT — is built from a static structure and
  knows its address and its offsets. A place is the address plus an offset. A mutation is not seen until a new
  compilation.
- **Ours, not the language's:** «the machine code must not know the address of its structure». From it came the graph
  pointer handed from call to call, the climb through the parents at every access (9–12 loads a read, speed), the
  root's references to the kernel, the positions of the ancestors kept in copies — and every form on this page.
- **Everything above this section is history.** What stays true from it: nothing is written into a clean graph for a
  frame operation; the kernel read (finder's tables) writes nothing into a creator's graph; a step holds an address
  and that makes the graph smaller (speed: up to 2.65 MB).

**The page of the form is owed by me, with measured numbers before and after.** Facts asked first:
speed — dev/k3-work/speed/path-step/STATIC-STRUCTURE.md: every detour in the translator with its lines and counts; the
loads of a read today and with «address + offset» (a constant of the C, or one base pointer read once); whether the
graph of a product can be static data of the C; what SLJIT does already; what is compiled anew after a mutation.
fifth — how a product gets its graph today and what stands in the way of static data. finder — the table of
correspondences for the cases not known in advance (CORRESPONDENCE-TABLE-20261229.tsv).

**For him, when the form is ready, as a list and not a change:** semantics :3609 «R0's graph pointer is local; there is
no permanent global root pointer or static C mirror of the program data» — a sentence of the redaction that his rule
seems to speak against.

## «Static» is the built graph (his words, 29 December, to my «static data or built at start»)

«ЧЕМ построение графа при fromLmx отличается от статичного? НИЧЕМ. У нас специально компиляция проходит _на
построенном графе_».

**Facts (speed, dev/k3-work/speed/path-step/STATIC-STRUCTURE.md, f707fe22f; by reading, no runs):**
- A product does not hold its graph as data: at start `stub.load` reads the text beside the binary and builds the graph
  in R0's arena (stub.lm2 :341); unit.lm2 :595, :1010 write `lm0_graph` and R0's pointer from the Thread.
- SLJIT (docs/runtime_server/sljit, not in the kernel) already puts the addresses of records, rows, literals and bodies
  into its code as constants (links.lm2 :230, :515–519, :570–601).
- The kernel keeps no mark of stale code; code changes only by compiling again, which is the book's rule (:1546,
  :2465, :3390) and his.
- Loads of one read, by reading the emitted C: a climb of 3 up and 2 down is 7 loads and 5 calls where TinyCC does
  not inline; a hidden formal 1–2 and the passing at every call; address + offset 1 load with the address a constant,
  2 the first time and 1 after with one base read into a local.

**So the place to mend is the translator to C:** it runs on a built graph, with the addresses and offsets in hand, and
writes code as if they were unknown. Emitting the graph as C initialisers is not the direction.

**Ours to settle, no question for him (asked of speed and fifth):** which build paths compile in the run where the
built graph lives (constants) and which execute in a later process where the same text is built again (the same
offsets, one base); and whether the builder's layout is the same from run to run.

**His closing words on it (29 December):** «У нас специально вся вообще динамика только в кадре. Специально компиляция
только на endturn и до него считается что граф не мутировал. ЭТО СЛОЖНЫЙ СЛУЧАЙ СИ СТРУКТУРЫ !!!!!» The page of the
form is written from this and from nothing else: for native code the built graph is a C structure — its address and
its offsets, taken at the compilation, which runs at `endturn`. No question on it goes to him again.

## THE FORM FOR PLAN 72 (29 December, from his rule and the facts below; D, mine; nothing run by me)

**The rule, his:** the graph is a C structure, a complex case of one; all dynamics live in the frame; the compilation
runs on the built graph and only at `endturn`, the graph counted as unmutated until then; native code knows the
address of the structure and its offsets.

**What the kernel does instead (speed, STATIC-STRUCTURE.md 08da3e248, by reading):** the compile graph and the run graph
are not the same graph — the tool compiles on a graph built from the SOURCES joined (with the dead drafts of
declarations: 137 802 name rows), the product runs on a graph built at its start from the written text `lmx.lmx`
(stub.lm2 :341), in a later process. For one text and one kernel the layout repeats (a record is a chunk ordinal and
an offset; chunks come from malloc, offsets only from the sequence of allocations), but between those two graphs it
does not. So the translator cannot use what it has in hand, and hands the graph pointer and climbs instead. Only SLJIT
compiles in the process that runs, and it already writes addresses as constants.

**72.1. The compilation runs on the graph that will run.** The tool writes the text first, reads it back and builds
the graph from it exactly as the product will at its start, and compiles on THAT graph. Then every record has in the
product the chunk ordinal and offset it had at the compilation. Price: one more building of the graph in the compile
process (seconds and MB to be measured). Judge: a self-check that compares (ordinal, offset) of sampled records written
at the compilation with those found at the start — equal for the kernel, Mix and Commander; the generations equal.

**72.2. A place in the C is a chunk base plus an offset.** The code reads the table of chunk bases once (about two
dozen words for the kernel; the count is to be measured) and then reads a place by one load. Where the compilation and
the run are one process (SLJIT, any compilation at `endturn` in a running program) the address is a constant. What
goes: `lm0_graph` handed from call to call, the writer of climbs, the hidden formals that carry the owners' places,
the local at the head, the letter G of a shape. Judges: generations 2 = 3; the whole table on both roads with the same
answers; no `up()` in the kernel's C (428 today); the loads of one read measured, from 7 loads and 5 calls (TinyCC, a
climb of 3 up and 2 down) to 1–2; the time of the self-build and the instructions of the acceptance before and after.

**72.3. The builder writes the address into the step of a written path.** The name stays only in the table address →
name. Judges: the bytes of the kernel's graph (up to 2.65 MB less, speed's upper bound) measured; the interpreter
makes no lookup by name on a written path; `sys.toLmx` gives the same text as before. Still to come from speed and
finder: who reads a step's name today, and the steps that cannot take an address at the building.

**72.4. What a frame makes is another structure — NOT written in detail yet.** A copy made in a frame (a `merge`, an
instance of an Array, the graph of a made actor) has its own address; its methods are given the Structure they run on
and read its fields by the same offsets; a place that was not copied is the place of the original. Where the layout of
a value is not the one the code was compiled for — his witness of October: `Model.x` in slot 0, `Later.x` in slot 2,
the code of `Later` over the result of `merge(Model; Later)` must reach the physical `result.x` — the correspondence
answers: identity where the layouts coincide, the table otherwise. It is established at the reception and belongs to
it (the contract, L2_spec 14: «It belongs to the reception or traversal that obtained it… The arena has no persistent
store of these concrete field maps»), which is his «вся динамика только в кадре». His words of 12 October («мы делали
таблицы соответствия адресов для каждого такого implements=true») and the old code (`lmx_implements_exec_register`,
`lmx_implements_exec_slot`, dev/l2src_sandbox, 58aff8998c; mac-finder's IMPLEMENTS-TABLE-20261229.md) stand behind
it; the October paragraph («selected code addresses fields through that table») and today's contract differ in where
the table lives, not in what it does — nothing is changed in the contract. Before this part is written: finder's
CORRESPONDENCE-TABLE-20261229.tsv (what kernel-3 has of it today), and his words of 12 October on native code: «Ссылки
на нативную реализацию копируются только для тела которое не менялось».

**Order and hands.** 72.1, then 72.2, then 72.3; all after 233; 72.4 is designed while they go. The translator and the
tool: Opus gives the executor on the third step of the chain (speed read it and holds the numbers; fifth holds T1 and
the arenas). The listings and the mechanical counts: finder, haiku, helper. Each slice reports its judges' numbers to
me.

**For him later, as a list and not a change:** semantics :3609 «R0's graph pointer is local; there is no permanent
global root pointer or static C mirror of the program data» (redaction) against his rule.

**His word that settles 72.4 (29 December):** «СПЕЦИАЛЬНО все изменения работающего графа объявлены опасными и
предлагается строить новый при желании что-то поменять или создать. И вы этого никак понять не можете...» The book
has it (semantics ru :2465: an edit of a working graph is not forbidden, does not refresh native methods, and new
code acts only after an explicit compilation and `endturn`). So 72.4 is short: what a frame makes — a `merge`, a made
actor, a letter — is a NEW graph, a static structure of its own, compiled on itself. Nothing is designed to let native
code follow a working graph that changes; if the kernel holds such a thing (a mark of stale code, a recompilation on
the trace of an edit, a hot replacement of a method's code), it is listed for me and not extended. The correspondence
at a reception stays what the contract says: a matter of the frame.

## 72.2 and 72.4 made exact (after Opus's reading, 29 December; D, mine)

My sentence «a new graph is a static structure of its own, compiled on itself» read literally gives a thousand
compilations for a thousand instances. That is not meant, and his words say otherwise: «Ссылки на нативную реализацию
копируются только для тела которое не менялось» (12 October).

- **The code is shared** as long as the layout is the one it was compiled for. A compilation of its own happens only
  where the program asks for one (an explicit compilation, at `endturn`).
- **The base of a method's own Structure comes with the call** — one pointer, as `this` in C++; the method reads its
  own data, and what is copied together with it, by offsets from that base. A method that may run on a copy cannot
  hold its own Structure as a constant.
- **A constant (or chunk base + offset of the one built graph) is a place that is never copied**: what lies under
  `immutable` — the kernel's modules, immutable code and data. His words of 12 October: «independent: const: immutable:
  должен лежать в старой арене, всё остальное -- нет».
- So in 72.2 «`lm0_graph` goes» is true of the OUTER places: the fetching of a callee's graph through the root (164 of
  the 172 climbs of the kernel's C) and the reading of an immutable place by a climb. The pointer of the method's own
  Structure stays.
- **The judges of 72.2, corrected:** no `up()` in the kernel's C stays (its code is immutable modules, and its two
  readers of a root place read a place that is never copied). For a program, a climb may remain only inside a mutable
  chain that is copied together with the Structure; such places are counted in Mix and Commander before and after.
- **Still not written (72.4):** how the one shared code reaches a mutable place of its Thread's graph that is outside
  its own Structure (the state of a module at the root, which a made actor gets as its own copy): by the base of the
  Thread's graph and the same offsets if the copy keeps the layout, or by the correspondence if it does not. It waits
  for finder's table and the counts; nothing is announced.

**Why an edit is only «dangerous» (his words, 29 December, closing the topic):** «Почему только объявлены опасными?
Потому что если СИ структуру СИ код не использует прямо, то с ней можно делать что хочешь. Никто не мешает Си
передать этот адрес в функцию чтобы та что-то делала хоть пироги пекла или как-то интерпретировала по своему. ВСЁ».
The danger is only for compiled code that uses the changed part directly; the rest is data. The interpreter, the
`sys.*` methods and the editing of a graph are functions handed the address: nothing special is designed for them in
any slice of 72.

## ONE GRAPH: no second working copy (his words, 29 December) — 72.1 reworded, SLJIT turned

«Пониженный граф это форма бага, очередной "рабочий" дубль второй. Это Астра опять сочинила. Sljit надо написать
аналог нативных методов, а не второй граф» — to my ruling that SLJIT's lowered graph (`sys.fromLmx` of the L1 text)
«may exist during compilation» and be kept alive with the code for a time. Both rulings are cancelled.

- **SLJIT** is written as the analogue of native methods: machine code for the methods of the working graph, by the
  rule of 72 (shared code, the base of the own Structure with the call, constants only under `immutable`). No lowered
  graph, not as an intermediate either; no guard that keeps one alive. sonnet gathers the facts (where the second
  graph is built, what is taken from it, where to take that without it); Opus names the one executor (`sys.translate`'s
  machine code is cloud-opus's by AGENTS).
- **72.1, reworded.** My «the tool writes the text, reads it back and builds the graph again» made a second graph in
  one process. Rightly: the product runs on the graph it was compiled on. The tool builds the graph from the text that
  ships, by the same builder, and compiles on it; no graph «from the sources with the dead drafts» stands beside it.
  Judges: (chunk ordinal, offset) of records equal at the compilation and at the start; ONE graph of the program in
  the tool's process at the translation (live roots and bytes counted).
- **The same class, already given out by Opus:** the expansion of a Structure's name that writes the leaves as text and
  reads them by the reader again (walk.lm2 :5310).
- **Asked of finder:** every place of the kernel and the drafts where a graph or a part of it is written as text and
  read back, or built a second time.

**Correction to the facts of the form (speed and fifth, 29 December, later):** «the compile graph carries the dead
drafts of declarations, 137 802 name rows» was coder's count of 28 December, BEFORE S1 of the builder. In 233 the
builder's `continued` builds in its own arena and Emit carries over only what the cells hold; sonnet's judge of the
graph on 232L found 0 dead rows at the start; fifth confirms by a count on 233D. The two graphs still differ, for other
causes (fifth, dev/k3-work/fifth/static/PAGE-72-1.md): the tool appends texts one by one while the start reads the
text in pieces of 256 KiB and more, each a pass of the builder and an Emit of its own; other data lie in the arena
beside the graph; and Emit walks the `native` table by hash slots of addresses, so the order may depend on the layout
of the process (not tried). 72.1 stands on these. The text of a product: the bytes the tool already hands to the
builder, in the recipe's order; whether as one joined text or as the same sequence of pieces is decided by fifth's
byte-for-byte check (package files are appended INSIDE the package's Structure, and a shift under `name:` may change
multi-line texts and `###` blocks).

## «72.2 and 72.4 made exact» is WITHDRAWN as a requirement (his words, 29 December)

Opus sent Astra the sentence of that section — «a ready address may be written into the code only for what is never
copied… the method gets its own structure by one pointer at the call… otherwise code built for one structure would
read foreign data on its copy after a merge or in a made actor» — and the author answered me: «Объясни ты опусу!!!!
… Только что с fable объяснял. ОПЯТЬ?»

It was the same limitation for the third time that night (the empty positions of the ancestors; F4; this). His model
has no such problem: native code is built from a static structure and KNOWS its address and offsets; all dynamics are
in the frame; what a frame makes is a NEW graph, another structure, compiled on itself at `endturn`; what is not
compiled for a structure works with it as a function handed its address. Nothing is restricted about which address
may stand in the code.

**So:** the section above stays on the page as history, not as a requirement of 72.2 or of the task for Astra. The
executors write from his words; what comes out is shown by numbers and rows. The judges are of behaviour only: a copy
made by `merge` and a made Thread read their OWN data (14.3.3); the acceptance answers as before; no call of the
Reader or the Builder during a compilation; after an edit the old code runs until an explicit compilation and
`endturn`. The question «and what of a copy?» is not brought to him again by anyone: it comes to me, and I answer in
his words.

## HIS LAST WORD ON IT — every derivation of mine above is void (29 December)

To my «what a frame makes — a merge, a made actor, a letter — is a new graph, another structure, compiled on itself
at `endturn`»: «Что за ахинея!!!!!!! Куда копируется? В КАДРЕ МОЖЕТ создаваться только другой граф!!!! И экземпляр
бинарника должен вычислять адреса по старым смещениям в точности как в си при экземпляре структуры!!»

- In a frame only another graph can be created. «A copy», «copied to», «what is never copied» are our words, not his.
- The same binary works on that graph as C code works on an instance of a structure: the address of the instance and
  the old offsets. There is no compilation of its own for it.

**Void on this page:** F1–F6; «a constant only for what is never copied… the base with the call… or the code would
read foreign data» (the section «made exact»); «a new graph, a static structure of its own, compiled on itself» (the
paragraph «His word that settles 72.4» and the section that withdrew «made exact»). Three times that night I derived
a mechanism from his words and three times he threw it out, in different directions. **No more derivations:** the
executors (Astra for SLJIT, speed and fifth for 72.1–72.3) get his sentences word for word; how the code is laid out
is shown by the executor's page and by numbers; I judge by behaviour — the acceptance answers as before, the
generations are equal, a graph made in a frame is worked on rightly by the same binary.

And to the same phrase once more: «На каком себе он компилируется??? На endturn его уже нет нигде. Транслятор там
потребляет какой-то граф!!!» What a frame made is gone by `endturn`; the translator at `endturn` consumes the graph it
is given.

**His closing sentence (29 December):** «Это просто форма выражаться. В реальности у нас только большая си структура
и куча обвязок вокруг нее описанных такими же структурами. ВСЕ!!!!!»

## 72.4 HAS ITS RULE, in his words (to Opus, 29 December)

«С каких пор код собранный для одной структуры не будет работать на другой такой же при известных ему смещениях????»
«Смещения даёт таблица соответствия после satisfies !!! Всё!!!»

Code built for one structure works on another such one by the offsets known to it; the offsets are given by the table
of correspondence after `satisfies`. With his words of 12 October («мы делали таблицы соответствия адресов для каждого
такого implements=true») and the contract (L2_spec 14: an established correspondence maps required model fields to the
candidate's actual physical fields, including differing field order; the `satisfies` result is cached).

**What the page of 72.4 will hold, and nothing else:** these sentences; what kernel-3 has of the table today (finder's
CORRESPONDENCE-TABLE-20261229.tsv and mac-finder's IMPLEMENTS-TABLE-20261229.md: the old code
`lmx_implements_exec_register` / `lmx_implements_exec_slot`; in kernel-3 not found yet; the cache of `satisfies` not
found by reading either — a row is ordered); and the tasks that follow from what is missing. No mechanism of mine.
