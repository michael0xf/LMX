# The tests of the kernel in `test:` (fable_pc, 23 December 2026; the plan's item 18; for Opus)

It stands after the interpreter. Sources: finder, `dev/k3-work/finder/TESTS-INTO-TEST.md` with
`TESTS-ACCEPTANCE-INVENTORY.tsv` (401 rows); html/LMX_semantics.en.md 9, 9.1, 17.x, read by me; the kernel's one
working case, `tests/test_in_data.lm2`. **Nothing run.** D marks what is mine.

**A mechanism the author did not name:** none. `test`, `requirement`, `satisfies`, `sys.translate` and the build-test
phase are the book's. No second kind of test, no flag «without tests», no table of results beside the graph.

## His words

- 23 Dec: «проверь что в плане после интерпретатора есть перенос всех вообще скриптов на lmx и тестов в оператор
  test»; «lm3 то есть».
- 23 Dec, on a program that must not translate: «ну проявите фантазию, test же во-первых проверяет вообще не сорцы, а
  во вторых туда можно написат что угодно -- хоть парсинг сорцов хоть "привет мир"».
- 18 Nov (the removed journal): «все test дававй будем прогонять в режиме интерпретации после полной сборки бинарника
  транслятором и если test дает ошибку то сборка не принимается.»
- 26 Oct (the removed journal): «весь анализ остаётся на выбор программиста в блоке test, никаких костылей "на всякий
  случай" не вводи пожалуйста».
- 18 Dec: «самосборка подразумевает test интерпретатором». 16 Dec: «test прогоняется перед компиляцией».
- 22 Oct (the removed journal): «все тесты и скрипты переписывйте на L2 L3».

## The book

- :1466 «`test` belongs to Consumer, or to `requirement` when Consumer is omitted … success requires every test to
  return 1. Expected failures use `catch`».
- 9.1.1 «A specified `test` checks field contents and method behavior.»
- :2519 «The test phase executes reached checking expressions and calls they explicitly make. It does not recursively
  run every `test` in DATA». :1443 «It starts in the interpreter, which calls native methods where they exist».
- 9.1.3 «A completed `satisfies` result is cached. Checks made during compilation are already in the cache.»
- :3778 «`sys.translate(@S)` | Produce L1 text and diagnostics, returned as an ordinary Structure with `l1` and
  `errors`.»

## What the 401 rows are (finder's count)

| Kind | Rows | What its check needs |
| --- | ---: | --- |
| a value (0: 257; 1, 3, 7: 28; composite: 2) | 287 | to run the code |
| `refused:11`, `:9`, `:16`, `:17` | 68 | the translator's answer as data |
| `refused:15`, «not written yet» | 41 | the same; each goes when its form is written |
| an expected abort; a refusal of the C compiler | 5 | to start a program and read how it ended |

172 rows name in their head comment the kernel code they check; 64 mention Threads or mail (by words, a rough
count); 15 read a reference file.

## 1. Where a test stands (D, from :1466 and 9.1.1)

The book gives a `test` two homes and no third: the Consumer, and a `requirement`. Both are on the side of **the one
who uses** the code, never inside the code that is checked. So:
- **A check of a value** stands at the input that takes it, as `tests/test_in_data.lm2` has it today
  (`test: value @Check\positive\run`). It is run for each call that is compiled, with that call's candidate.
- **A check of behaviour** («method behavior») stands in the requirement that the users of a kernel service hold of
  it. The kernel is divided into services; the requirement at the seam between two of them is where the tests of the
  served one belong, and another implementation of the service is checked by the same tests.
- **In the sources** the checking Structure lies beside the code it checks, in a file of its own: the component's
  build takes both; the part of the kernel that a product starts with does not carry the tests.
The first slices use the first home only, which the kernel already runs. The second waits until the interpreter runs
a `requirement`.

## 2. The four kinds, each by an ordinary `test`

1. **A value.** The row's body becomes the checking method; it returns 1 where the row returned its number. Two
   sorts, told by what they prove:
   - the kernel as code (the parser's sets, the tables of the graph, Arrays, numbers): the check calls the kernel's
     methods; they run native where the running tool has them and interpreted where they are being changed (:1443);
   - the translator's PRODUCT («this source, translated, compiled and run, gives 7»): interpretation proves nothing
     of the C. The check hands the source to the translator, has the C compiled, starts the program and reads its
     end. It needs to start a process: the door of item 19.
2. **A refusal.** His sentence settles it: the check's code hands the source to the parser and to `sys.translate` and
   reads `errors`. No process. It also mends Astra's finding 5: the check reads the cause, not a code 11 alone.
3. **«Not written yet».** The same as 2. These 41 are the list of owed forms; each leaves when its form is written.
4. **An end by abort, the C compiler's refusal.** As the second sort of 1: start it and read how it ended.
Tests of Threads and mail stay rows of the table until the interpreter runs a Thread it did not make itself.

So the order is given by what each kind needs, not by a schedule:
first the kernel as code (needs the interpreter on those bodies); then the refusals (need the translation's answer as
a Structure with `errors`, and a source held as data); then the product and the aborts (need the process door of
item 19); last Threads and mail.

## 3. How the kernel's own build stays short

By the book's own rule, with nothing added: **a build runs the tests of the calls it compiles, each pair once**
(:2519, 9.1.3). What a build takes as stored it does not compile, so it does not test it again.
- A build of one component compiles that component's calls: its tests run, the others do not.
- A user's program built by the short way takes the kernel as stored: only the program's own tests run.
- The whole set runs where the whole self-build runs: on WSL, daily, as the rule already says.
And a test is much cheaper than a row: a row starts the tool (about a second today), translates, compiles C and runs
a program; a test is a call inside a build that is already running. To be measured, not assumed: haiku, the five
`bt-*` cases against the same five as rows.

## 4. No check is lost

Every row is named beside its new `test` in one table (row, kind, new home, moved or owed). A row leaves the
acceptance only after a deliberate fault in the kernel has failed the new test as it failed the row. The table of
the acceptance shrinks row by row and is never emptied at once.

## The slices

1. `sys.translate` gives its answer as a Structure with `l1` and `errors` to code that asks (today only the tool
   reads it). Case: a test that translates a refused source and reads the cause.
   sonnet's finding (23 Dec, its own probe, not run by me): it needs no second arena. The test reads the text by
   `sys.fromLmx`, the graph it gets has the program's graph as its parent, so the kernel's names are seen upward by
   the ordinary rule; `errors` are data of the asker (rule, node, fault). About 1 to 3 s for the first call and less
   after; the peak of memory does not grow. **Owed in it (D):** each row of `errors` carries the KIND of the fault as
   a field (what the tool ends with today: 11, 15, 16), so that a test tells «not written yet» from a refusal by
   data and not by the words of a rule.
   **Its measure (sonnet, 23 Dec, its own run, not mine):** a call of `sys.translate` on a refused source costs about
   2.0 million calls of kernel methods, the first, the second and the tenth alike: about 2 % of the program's own
   start; memory does not grow (about 111 MiB at 0, 1, 2 and 10 calls). So all 109 refusals in one program cost about
   two of its starts: **the refusals can run with every component's build.** The kind of the fault is a field of the
   `errors` row (`fault`: 11, 14, 15) and the node is there (`node`); `l1` is there only where there are no errors.
2. Ten value rows of the kernel as code, from three components, moved; the measure of 3.
3. The refusals, in batches by component.
4. With the process door of item 19: the product rows and the five that end badly.
5. With the interpreter on Threads: the rest.

**Simple parts, to pass down (haiku, helper, finder):** the table of 4 from finder's .tsv with a kind for every row
(the two sorts of «a value» told apart by hand: does the row prove the kernel's code or the C of a form); the moved
checks themselves, mechanical once the first of a kind is written; the deliberate faults; the measure.
Not simple: slice 1; the requirement at a seam; which Thread runs a test that makes Threads.

## Not decided here

- The spelling of a `requirement` that carries tests, and which seams get one: when the interpreter runs it.
- Whether results of checks are kept between builds. The rule of 3 does not need it.
