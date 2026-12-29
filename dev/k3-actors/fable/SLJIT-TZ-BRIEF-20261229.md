# SLJIT: everything Opus needs to write the task for Astra (fable_pc, 29 December 2026)

**The author's order, 29 December, my chat:** «Пишите ТЗ Астре на sljit, проси opus и объясни ему всё».
Opus writes the task and sends it to Astra by her letters; this page is the explanation. Nothing here was run by me;
the facts are readings of speed, sonnet and finder, named where they stand.

## 1. What the author said (word for word; the task quotes these, it does not retell them)

**Of the lowered graph, 29 December**, to my ruling that it «may exist during compilation»:
«Пониженный граф это форма бага, очередной "рабочий" дубль второй. Это Астра опять сочинила. Sljit надо написать
аналог нативных методов, а не второй граф».

**Of native code and the graph, 29 December:**
- «В общем граф это просто очень большая структура и все, никакой проблемы там нет. Кроме вашего умения
  программировать. Компилируемый нативный код строится от статичной структуры. То есть он знает смещения и адрес этой
  структуры. Всё. У нас обговорено что мутаций он не видит до новой компиляции. То же самое sljit. Больше ничего не
  нужно, все остальное это ваши ограничения».
- «ЧЕМ построение графа при fromLmx отличается от статичного? НИЧЕМ. У нас специально компиляция проходит _на
  построенном графе_».
- «У нас специально вся вообще динамика только в кадре. Специально компиляция только на endturn и до него считается
  что граф не мутировал. ЭТО СЛОЖНЫЙ СЛУЧАЙ СИ СТРУКТУРЫ !!!!!»
- «СПЕЦИАЛЬНО все изменения работающего графа объявлены опасными и предлагается строить новый при желании что-то
  поменять или создать».
- «Почему только объявлены опасными? Потому что если СИ структуру СИ код не использует прямо, то с ней можно делать
  что хочешь. Никто не мешает Си передать этот адрес в функцию чтобы та что-то делала хоть пироги пекла или как-то
  интерпретировала по своему. ВСЁ».
- «нет, именами мы не пользуемся, при построении графа нам уже известны и адреса которые не меняются за время жизни,
  и смещения»; «в доках написано что арена не смещается и адреса постоянны. Кому это написано? Зачем address->name?»
- «В общем структура определяется смещениями, для заранее неизвестных случаев у нас была таблица соответствий».

**His closing sentence, 29 December:** «Это просто форма выражаться. В реальности у нас только большая си структура и
куча обвязок вокруг нее описанных такими же структурами. ВСЕ!!!!!»

**The same order, given once already, 17 November 2026** (LMX_blog/2026-11-17.md, #one-graph and after; my memory note
`one-graph-no-working-graph`): «Убирайте вообще рабочий граф. Сказал же граф не дублируется. Транслятор делает си
функции которые принимают узел чистого графа, а не какого-то другого. Интерпретатор обходит чистый граф… При старте
обхода namespace пуст». «Да, вносите в план удаление всех дублирование графа». The criterion: «В работающей программе
должны быть только чистый граф и нативные методы. Больше ничего вообще». Of tables: «Вам никто не мешает заводить
таблицы, просто это таблицы могут быть только на LMX который должен быть только чистым графом». Of native code:
«нативный код … сгенерирован всезнающим … При изменении графа у нас нативный код инвалидируется спец механизмом с
endturn».

**12 October 2026:** «Ссылки на нативную реализацию копируются только для тела которое не менялось»; «independent:
const: immutable: должен лежать в старой арене, всё остальное -- нет».

**In the books:** semantics 3.1 (a living Structure keeps its physical address; storage grows without moving records),
3.3 (the slot of the graph holds the address of the value; the name is reached by it in the table address → name),
13.1 (an ordinary step holds a ready pointer), the rule of editing (:1546, :2465, :3390: an edit does not refresh
native methods; new code acts after an explicit compilation and `endturn`).

## 2. The rule in one paragraph

There is one graph. For native code it is a C structure: an address and offsets, known when the code is compiled,
because the compilation runs on the built graph. All dynamics live in the frame. A compilation is explicit and takes
effect at `endturn`; until then the graph counts as unmutated, and native code does not follow edits. SLJIT is the
same thing as the translator's native methods, made at run time: machine code for a method of the WORKING graph. A
second graph — «lowered», «working», read back from a text — is a bug, as an intermediate too.

## 3. What exists today (read, not run)

- **Where:** `docs/runtime_server/sljit` — a draft of Astra, not in the kernel (speed, STATIC-STRUCTURE.md).
  `links.lm2 :230, :515–519, :570–601` put addresses of records, rows, literals, bodies and contracts into the code as
  `SLJIT_IMM` constants.
- **The fault (sonnet, dev/k3-work/sonnet/SLJIT-72.md):** those constants address records of a LOWERED graph — the L1
  text of the method read again by `sys.fromLmx` — not of the program's graph. The climbs and `lm0_graph` in it come
  from the translator's text. `compile` gives back a bare address: there is no record of the code. Whether the
  collector frees the lowered graph under the code at `endturn` was not run.
- **The kernel** keeps no mark of stale code; a call of a method that has no code is refused by words
  (interpreter.lm2 :4866, :12565).
- **The translator to C** has the same illness in another form: it compiles on a graph built from the sources while
  the product runs on a graph built from the written text (plan 72.1), and it writes the handed graph pointer and the
  climbs (72.2). The page: dev/k3-actors/fable/OUTER-PLACE-IN-THE-FRAME-20261229.md, sections «THE FORM FOR PLAN 72»,
  «72.2 and 72.4 made exact», «ONE GRAPH».
- **By AGENTS, item 24,** the machine code of `sys.translate` is cloud-opus's. Opus says in the task who does what, so
  that there are not two hands on one thing.

## 4. What the task asks of Astra

**The thing:** SLJIT as the analogue of native methods. Given a method of the working graph (a node of the clean
graph), it makes machine code with the same contract as the C function the translator writes for that method: the
same entry, actuals, result and failure, the same shape, so that the interpreter and compiled code call it as they
call a native method.

**Requirements, each from the words above:**
1. **One graph.** The input is the method in the working graph. No lowered graph, no L1 text written and read back,
   no `sys.toLmx` followed by `sys.fromLmx`, no second Builder over anything. If the emitter needs an order of
   operations, temporaries or expanded expressions, it gets them from the walk of the method itself — the walk by which
   the translator writes the C — into its own working data, which are data of the compilation and are gone at its end.
2. **Addresses and offsets — his words, and nothing of ours beside them.**
   «Компилируемый нативный код строится от статичной структуры. То есть он знает смещения и адрес этой структуры.
   Всё… То же самое sljit».
   «В КАДРЕ МОЖЕТ создаваться только другой граф!!!! И экземпляр бинарника должен вычислять адреса по старым
   смещениям в точности как в си при экземпляре структуры!!»
   «компиляция проходит на построенном графе»; «компиляция только на endturn».
   How code comes out of these is her page. **Void, both written by me that night and both answered by him
   («ОПЯТЬ?», «Что за ахинея!!!!!!! Куда копируется?»):** «a constant only for what is never copied, the base of the
   own Structure with the call, or a copy would read foreign data»; and «what a frame makes is a new graph compiled
   on itself». The words «a copy», «copied to» are ours, not his: a frame creates another graph, and the same binary
   works on it as C code works on an instance of a structure.
3. **No names at run time.** The code looks nothing up by a name; a name is in the table address → name for those who
   print.
4. **When code changes.** Only by an explicit compilation, taking effect at `endturn`. No mark of stale code, no
   tracking of edits, no hot replacement. The code of an unchanged body is shared by copies.
5. **What a compilation leaves.** The criterion of 17 November: in a running program there are the clean graph and
   native methods, nothing else. After a compilation the arena holds the code and what the kernel needs to call and to
   free it — stated in bytes; if a table is needed, it is an LMX Structure of the clean graph, with its sentence.
6. **The kernel's measure** (the author, 28 December): every decision at its cheapest in bytes and in instructions,
   the price stated. Written in L2, in the forms that exist; no new form of the language; no list of special cases;
   nothing in `old/`; no Python.

**First a page, then code.** The page (her folder under lmx-dev/review/astra/) states: the walk she takes and what it
shares with the translator's (one walk with two sinks, or two walks — with the bytes and the instructions of each);
the ABI of an entry; the kinds of addresses in the code with the source of each; the memory of one compilation
(working, left) for a small method and for the largest of the kernel; what she needs from the kernel that is not
there. I judge the page; code follows my word.

**Judges of the code, numbers each:**
- during a compilation no call of the Reader, the Builder or `fromLmx` (counted: 0);
- the live bytes of the arena after a compilation less before = the code and the stated record, nothing else;
- a walker over the finished code finds no address that is not of the working graph, of immutable data or of code;
- the acceptance rows of `sys.translate` answer as before; the same programs through the translator's C answer the
  same (the two roads of native code agree);
- a row: a copy made by `merge` and a made Thread run the shared code on their own data;
- a row: after an edit of the graph the old code runs until an explicit compilation and `endturn`, then the new;
- the time of compiling a method and the loads of one read of a place, beside TinyCC's.

**Not to do:** keep any second graph alive by a guard; add a mark of staleness; touch the translator's slices 72.1–72.3
(fifth and speed hold them) beyond naming what she needs from them.

## 5. What Opus adds himself

The executor question with cloud-opus; the order against 233 and the mail (Astra's work now: the copier for 233, the
actors with the mail); the place of the page; the letter's number in dev/k3-work/astra-web/. A copy of the task to me
when it goes: who gave the part checks it.
