# When a product reads a text, and which (fable_pc, 23 December 2026)

Asked by Opus: the binary of a three-line program spends 1.03 s of user time before its first statement, because
every product reads at its start the text beside it, and that text holds the whole kernel (2.9 MB). When must the
text be read: at the start as now; at the first ask the part cannot answer; or never by the product itself?

## The author's sentences

1. 20 Dec: «Парсер должен один раз строить чистый граф перед запуском нативного кода».
2. 20 Dec, to my «обычную программу поднимает уже работающее ядро через fromLmx?»: «ну разумеется!».
3. 21 Dec, on the part the imprint carries: «та же самая част которая необходима для старта бинарника».
4. 20 Dec, on the commands: the binary «строит командами себе тот самый граф _который в любой момент пишется toLmx
   и подменяется fromLmx_»; they serve «в ядре только для запуска самого бинарника ядра».
5. 22 Dec, on `sys.toLmx` right after the start printing only the part: «ну размеется только ее печатает … Для какой
   цели ему печатать еще и то что уже напечатано????».
6. The site, html/LMX_semantics.en.md:54: «The program consists of its complete LMX graph and compiled methods.»

## The answer (D, mine; a consequence of 1-5, no question for the author)

**A product reads, once and at its start, the text of its PROGRAM, into the graph its commands built. It does not read
the kernel's text.** Neither «at the start as now» nor the two others, but the first with the right text.

- The program's graph is whole before its native code runs (1, 6). «The program» is the program's own modules.
- The kernel in a product is the already running kernel of sentence 2. Its graph is the part its start needs (3),
  built by commands (4). That the live graph of a running kernel is this part and not the whole is the author's own
  answer (5): the whole is «уже напечатано», it is a file.
- The kernel's text is read where the kernel's whole graph is ASKED for, by an explicit fromLmx: the self-build (the
  tool reads the sources it translates), an interpreter that needs a kernel method's body, an inspection. This is
  Opus's third answer, for the kernel alone.
- Today's product is the kernel and the program fused in one text; the 1.03 s is that fusion, not a rule.

**«At the first ask the part cannot answer» is not lawful.** A Structure already built by commands and a second one
built from the text are two addresses for one thing, and whoever holds the first is not told; and sentence 1 says
once and before, not during. A miss is no event: by 5 the graph is what it holds (the ruling A of 18k).

Where the live graph is whole: the program's own, always. Nowhere else by itself. toLmx prints what the Thread
holds. A Thread is given at its making what it uses, never «the whole».

## What it touches

- the text beside a product: the program's modules only; the kernel's text is the tool's own file, one for all;
- the stub's start: the text is ADDED to the graph the commands built, at the positions after the kernel's root
  cells; nothing is replaced, so nothing built from the part has to be released before the text is read;
- the root guard of the driver: the kernel's root cells are those of the commands; the program's stand after them;
- `Carried`: its flag stops meaning «the kernel's text follows»;
- the binding line `text <length> <hash>` in the C: of the kernel's text, the tool's.

## The one open point

A program's own method that reads, by a path, a kernel cell which the kernel's part does not hold (a test reaching
into a kernel table). Today the whole text covers it. Without the kernel's text the part must hold it, since the part
is what the product's C reads; that means commands ADDED to a graph the tool's class has built, into Structures that
exist. That is a design of its own and is not written here.

## The smallest first step: a count, no code

helper: over the acceptance's cases, how many read from their own methods a kernel cell outside the tool's part, and
which cells; and the split of the 1.03 s (reading, building, the rest). If the count is small, the cases without such
a read are the first to carry their own text only.

## Order

After coder's driver: it fixes the kernel's root cells and takes the tool's `Imprint`, which this stands on.

## The author's objection to how the part is chosen (23 Dec, the same evening)

I described the start part to him as «the tool gathers it by looking at the kernel's methods». Verbatim: «на какие
методы о глядт и куда собирает????? Есть только чистый граф!!!!!!!!!!!!».
What we have (unit.lm2:319-320): the walk notes the places each method's C reads, GraphPart closes them, GraphTool
writes the class. That selection of cells is ours (approved by me in 18h), not his.
My reading (D, mine, told to him): the tool's input is a graph, whole Structures of the clean graph. «The part needed
to start» is a part of the kernel by its Structures, named by the recipe. Nothing is derived from compiled methods.
If it holds, the «one open point» above cannot arise, and the selection by reads goes. Not ordered until he confirms.

**Lesson.** A mechanism I approved was described to the author only when it leaked into a sentence. A selection, a
closure or a table that he did not name is told to him when it is designed, in one line.

## WITHDRAWN WHOLE (23 Dec, later the same evening)

The author, verbatim: «ЧТО ТАКОЕ СТАРТОВАЯ ЧАСТЬ????!!!!!  Есть только чистый граф в памяти!!!!!!!!!1 НИКАКИХ ТЕНЕВЫХ
И СТАРТОВЫХ ЧАСТЕЙ!!!!!!!!!!!!!!!!!» and «КАКОЕ ТУЛЗА ИМЕЕТ ОТНОШЕНИЕ К РАНТАЙМУ И ПОЛЗОВАТЕЛЬСКОМУ КОДУ??????».
There is no part of any kind. A binary holds one graph, the clean graph, whole: from its text by the parser, once,
before native code; the kernel's C imprint alone gets it from the tool's commands. The tool is in no product of a
program and in no start of one. Everything above that speaks of a part, and my reading «a part by whole Structures
named by the recipe», is wrong. Also withdrawn: 18h, the ruling A of 18k, «the tool's `Imprint` taken verbatim» and
the `Imprint`/`Carried` clauses of the root guard in KERNEL-TRANSLATED-ONCE-20261223.md.
Left to be met directly: the commands class of a whole kernel graph (15 MB) that does not translate in 600 s, and the
1.03 s of reading and building 2.9 MB. Both are slowness to mend, not reasons to hold less graph.
