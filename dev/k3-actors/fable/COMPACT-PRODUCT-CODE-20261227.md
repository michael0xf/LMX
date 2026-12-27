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

**Which build this page speaks of (the author, 27 December, to Astra-2;
[decision](../../../docs/DECISIONS.md#published-compact-build-has-the-loader)).** Two builds are published for a
platform: the full LMX Commander, and the embeddable LMX with the loader, which gives «язык со всеми возможностями»
and so holds the translator and the interpreter. «Сборка вообще без всего — это опция уже полного инструментария»:
the build with nothing in it is made on the spot by a developer who has a C compiler, and is not published. THIS
page is that local build: a product of the toolkit, and what we build every day. So:
- `start: compact` names the local product only. Both published builds are `start: full`.
- Points 1 to 4 stand as written, for that product. The published embeddable LMX is not cut by reach and has the
  interpreter by what it is.
- Step 2 (the incoming call and the turn of a Thread answered natively) serves the native Threads of the published
  builds too; the cut of step 1 does not touch them.
- My earlier sentence here, «the published compact build is point 2 plus the loader», was written before his words
  and is withdrawn.
- Two texts still call the mode with nothing «встраиваемое ядро»: the decision
  [#kernel-start-has-two-modes](../../../docs/DECISIONS.md#kernel-start-has-two-modes) and the contract's paragraph
  `#start-modes`. Since today «встраиваемый» is the published build that holds everything; the mode with nothing
  is the developer's local product. Both are mended (Opus, mac-opus), or the word names two opposite things.

## Not asked of the author

Nothing here changes a rule of the language. Points 1–4 are consequences of his words of 26 and 27 December, the
decisions of 16, 18, 20 and 23 December and the book's chapter on messages. He is told.

When step 2 is in a kernel, the contract's paragraph on the start modes gets one sentence (mac-opus): in the
compact mode the binary carries the machine code of those kernel methods only that the program reaches, and the
interpreter is among them only when the program itself calls it.

## Step 2 against the code: mac's page (27 December; D, mine)

`dev/k3-work/mac/COMPACT-B-20261227.md` (223d4524b). I opened the three places it stands on; I ran nothing, and
his trial of `sys.thread(@Worker)` on the tool of 225 is his.
- `interpreter_post.lm2:115`: one turn of a Thread's main algorithm is `Interpreter\…\run(arena graph graph …)`.
- `thread.lm2:56`: whether a new Thread has an algorithm of its own is asked of `InterpreterPost\…\main`.
- `exchange.lm2:945-961`: «THE ONE CALL of a letter and of an answer … checked as an ordinary call, made once» is
  `Interpreter\…\run(arena group method inputs value …)`; a path that leads to no method is refused at :949 with
  «a letter calls a method that is not there» (`Exchange\served\refused`); :896-921 opens an interpreter state only
  to read the `return:` line and learn whether the result is an address.

So step 2 has two parts, not one: the incoming call, and the TURN of every Thread made by `sys.thread`, whose CODE
is not compiled at all today (his trial). My sentence above, «an incoming call whose target is a compiled method of
the program is executed natively», stands; «the interpreter is in every product because of the mail» was half of
the cause.

**1. The turn of a new Thread: accepted, in the general form.**
- No rule special to `sys.thread`. What makes the translator print a method is a mention in translated text, by a
  call or by an ADDRESS. `@Worker` is a mention by address of a Structure that has CODE. First to read in the
  translator: what it does with `p :@ @(X\make)` when nobody calls `X\make`; `@Worker` goes the same road.
- At run nobody asks which Structure arrived. `sys.thread(x)` asks the node for its row, and the row travels with
  the copy of the graph (his finding, `graph_transfer.lm2:527`). So «arrives as a value → refused in a compact
  product» is too wide: the address of a Structure the text mentions by address has a row and runs natively. The
  refusal by words is at run, at `sys.thread`, for a node without a row.
- THREE states, never two: a row with a turn; a row that says «no CODE» (a Structure of DATA only that the
  translator saw handed over); no row (the translator never saw the node). «No row» is never read as «no CODE, it
  only answers letters»: a Thread that quietly does nothing where the whole product runs its algorithm is a silent
  difference, the one thing forbidden here. In a compact product «no row» is the refusal by words; in a product
  that has the interpreter it decides as today.

**2. The incoming call by the node's row and the thunk: accepted.**
- The letter's actuals are checked as today, «as an ordinary call» (book 15.10): their count, names, required
  inputs, and types through the recipient's conversion table. A letter with a wrong actual gets the same words on
  both roads; rows of the table for it.
- A method with hidden places: its general entry where one exists, words where it does not. Held as words, with a
  count of the rows that call such a method by a letter; a count above zero makes it work to do, not a rule
  («запреты нативного L2 введены ради скорости, а не из принципа»).
- A node without a row is refused by the road of :949, with its own words; no new outcome.

**3. The result's «is it an address» as one bit of the row: accepted, and it is the right source, not only the
cheap one.** A change of the graph reaches compiled code at the compilation on `endturn`; the compiled method
returns what it was compiled to return. The `return:` line read from the graph at run asks the graph about code
that may be older than it.

**4, 5: accepted** with the three states of point 1. For `sys.thread` the refusal comes at the call, not in a
letter's answer.

**The same road in every native Thread, of full products too.** It is the book's model (15.5.1), not a saving of
the compact mode; the interpreter answers for a node without a row. Judge: the whole table alike before and after,
and his estimate (2–5 times for a small method) becomes a measure.

His order, the incoming call first and the turn after it, is taken.

## Step 2, corrected by mac (27 December, later; his page 8e8e8c966; D, mine; I read `interpreter.lm2:10403-10417`)

**A letter is run by machine code already where the method has a row.** `exchange.lm2:961` enters the
interpreter, and the interpreter, entering a method, asks its row first and calls the thunk
(`Interpreter\state_group_method_from_count_to_int\by_row`, for letters too). Its own comment: «A row that takes
hidden places or declares a failure (takes 2 and 4) is not called, and one that takes the graph (1) only where the
graph is the running Thread's own». So two sentences of the section above are withdrawn:
- «the same road in every native Thread … his estimate becomes a measure»: there is no speed to gain for a method
  that has a plain row; mac withdrew the estimate. **The gain of step 2 is the size of the product and the price
  of entering the interpreter for each letter**, nothing else.
- the incoming call of point 2 is that same `by_row` with no interpreter around it: the check of the actuals as
  for an ordinary call, then the thunk.
**What to count before step 2** is therefore not the letters that go to a method of the program, but those that
go to a row that takes hidden places (2) or declares a failure (4): those the interpreter runs itself today, and
without it each needs a native way or words.
- A method that declares a failure is common, so (4) cannot be left to words. The incoming call carries a declared
  failure back by the thunk's own channel of failures, to the sender's `catch:` (15.11.2: «Declared throw | The
  associated ordinary catch receives its name and payload»).
- Hidden places (2): as ruled above, the general entry where one exists, words where not, by the count.
**Condition 1, answered on 226 (his run):** `p :@ @(X\make)` with no call prints `X\make`; `p :@ @Worker` prints
nothing; statements written directly in a Structure, a Thread's own turn, are compiled on neither 225 nor 226. So
the translator's part of step 2 is exactly this: `@Worker`, where `Worker` has CODE of its own, is a mention by an
address like `@(X\make)`, and that CODE is printed as a function with a row.
