# The compact product: which machine code it carries (27 December 2026)

D, mine. Asked by Opus on mac's page `dev/k3-work/mac/COMPACT-PRODUCT-20261227.md` (8c8e796d4): an empty program
weighs 1975 KB because the table `lm_native_rows` names every method of the kernel and `main` looks at it; with
only the reached methods it weighs 533 KB. I read mac's page, the decisions, the contract and the book's chapter on
messages. I ran nothing; the sizes are mac's.

## What I read

- Decisions: [two start modes](../../../docs/DECISIONS.md#kernel-start-has-two-modes) («у нас заявлено компактное
  встраиваемое ядро, вот в нём как раз ничего и не нужно»; «скрипт запускается интерпретатором — а в нём всё есть»);
  [the published compact build](../../../docs/DECISIONS.md#published-compact-build-has-the-loader) («третий вариант
  сборки — без всего, но с загрузчиком либ»); [compiled code does not call the
  interpreter](../../../docs/DECISIONS.md#native-code-does-not-call-the-interpreter); [the graph is data, not
  code](../../../docs/DECISIONS.md#graph-is-data-not-code); [the graph tool serves the kernel's
  start](../../../docs/DECISIONS.md#graph-tool-serves-the-kernel-start).
- Contract: `docs/spec/kernel-implementation.ru.md#start-modes`.
- Book, semantics 15.5.1 (:3072): «In a native Thread compiled methods call one another directly. In an
  interpreted Thread the interpreter executes the graph and calls the native implementation of a method where one
  exists. Native code never enters the interpreter.» 15.11 (:3195): an `ask` is «Explicitly addressed ordinary
  calls». 15.11.1 (:3214, :3216): a wait refers to «formed actuals»; arguments are checked «before sending».
  15.11.3 (:3234, :3236): «Receiving a letter as data does not execute its contents»; «The recipient executes the
  incoming call; … the mode of the Thread, chosen at `endturn`, preserve these rules». 15.10 (:3190): «Received
  text carries no running frame from another actor.»

## 1. `start: compact` has one meaning

No graph of the kernel, and so no method of the kernel that the program does not reach. The second half is not a
second rule, it follows from the first. A method of the kernel can be asked for in two ways only: by a call that
stands in compiled code, which the translation sees, or by a name or path met at run (a letter, interpreted text),
which is looked up in the graph. Without the kernel's graph there is nothing to look a kernel method up in, so a
method no compiled code reaches cannot run at all. With the kernel's graph every method can be named at run, so
`start: full` carries them all. One word in the recipe, no second word for the code.

His words say the same of the binary itself: «в нём как раз ничего и не нужно», «без всего».

## 2. The interpreter is not a root of a compact product

It is an actor of «всё» («скрипт запускается интерпретатором — а в нём всё есть»), a separate actor of which the
compiled part does not know. A compact product holds its machine code only when the program's own text calls it,
as with any other method; the mail service must not be what brings it.

By the book a letter does not carry code for the recipient to run. A `post` carries a target and FORMED actuals,
and the recipient executes the incoming call in the mode of its Thread; a native Thread calls its compiled method
directly. So in a compact product:

- an incoming call whose target is a compiled method of the program is executed natively: the target is found
  among the program's rows, the actuals are taken from the letter;
- data letters (`send`, `receive`) pass as they do today;
- a letter that can only be answered by executing text — a target with no machine code, a path that names a member
  of the kernel, text that arrived at run — is refused by words in the answer. It takes the road of a call whose
  target the recipient does not have; no new kind of outcome. The words name the way out: a build in the full mode.

Today the kernel answers every letter through the interpreter (`InterpreterPost`, `Exchange\reply`). That is the
state of the code, not the book's model, and it is the reason the interpreter is in every product.

## 3. Without a word in the recipe: the verdict the tool already gives

No new default. The tool already judges each program «own» or «whole» by its graph (plan item 31). The code
follows the same verdict: own carries the reached methods, whole carries all. «As today» and «small whenever
nothing asks for more» are then one rule, because the doubt that keeps the kernel's graph keeps the code with it.
`start: compact` turns a doubt into a refusal by words; `start: full` writes everything.

## 4. The text of the program stays read at the start

There are sentences against the graph embedded into C, and none for it as a mode of the build:
- «Граф — данные, а не код: порождённый вывод, растущий вместе с графом, для каждой программы не делается»;
- «Программа при запуске один раз восстанавливает чистый граф, затем идёт нативный код»;
- «Такой инструмент нужен только для старта самого бинарника ядра. Обычную программу поднимает работающее ядро
  через `sys.fromLmx`».
The same decision ends «Инструмент доступен и пользователю языка»: a user may apply the graph tool to his own
graph by his own choice. That is a use of the tool, written in the program, never a setting of the build. So 533 KB
is the floor of the build, and the 68 KB line of mac's table is not built.

Where the bytes of the text lie — a file beside the binary or the same bytes inside it for a target without files
— is not decided by any of these sentences and changes no rule; nobody asked for it, and it is not built now.

## The order of the work (mac, after 227)

1. **The cut by reach, the roots as they are.** Roots: `main`, the start, and the row of every method that stands
   in the product's own graph (the program's methods, and the groups of the kernel that the program's text names,
   carried by the ruling of 26 December). A definition is kept when a kept definition MENTIONS its name, by a call
   or by its address, not by calls alone. The mail service still reaches the interpreter, so it stays. This step
   changes no answer of any program. About mac's 881 KB.
2. **The incoming call answered natively**, as the book says. Then nothing in a product reaches the interpreter
   unless its own text does, and the letters of point 2 are refused by words. About 533 KB. This step changes
   answers only for a letter that needs text executed; finder counts first which rows of the table send one to an
   own product.

Conditions for both:
- the filter is written in LMX inside the tool, reads the marks `/*@ definition …` that the translator itself
  prints, and parses no C; mac's Python pass was the measure, not the implementation;
- a definition cut by mistake must fail the C build (an undefined name), never answer wrongly at run; the only
  place where a wrong cut could be silent is a row looked up by a string at run, and those rows are roots;
- the judge is the whole table with «own not PASS 0», every product that changes its size compared with its build
  before; equal generations prove nothing here (the tool is built full);
- a product judged «whole», and every build with `start: full`, is byte for byte what it is today.

The published compact build (the loader of modules, Astra-2's task Э) is point 2 plus the loader. What such a
product cannot do itself it gets as a module; the interpreter and the translator are separate actors, and another
Thread is reached only through `post`. That is the direction, not a part of this work.

## Not asked of the author

Nothing here changes a rule of the language. Points 1–4 are consequences of his words of 26 and 27 December, the
decisions of 16, 18, 20 and 23 December and the book's chapter on messages. He is told.

When step 2 is in a kernel, the contract's paragraph on the start modes gets one sentence (mac-opus): in the
compact mode the binary carries the machine code of those kernel methods only that the program reaches, and the
interpreter is among them only when the program itself calls it.
