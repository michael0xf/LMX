# Stage 3 of the build: the program's `test` forms run by the interpreter (fable_pc, 23 December 2026; for fifth)

Asked by Opus. Read: html/LMX_semantics.en.md :60, :1322, :1424-1445, :1456-1468, :3774, :3795-3802;
`lmx-dev/kernel-3/kernel/walk.lm2` :328-345, :3508-3509, :4789; a grep of `interpreter.lm2`. Nothing run.
**The author's own words in `LMX_blog/` are being collected by `finder`; this page is from the book and is corrected
when that report comes.** What is mine is marked D.

**What the author did not name:** one field in the answer of a translation, the list of the tests the walk met, beside
`errors` and `unwritten`. Ordinary data of the answer; nothing in the graph.

## The book

- :60 «The interpreter starts first because admission may require running a `test`.»
- :1322 «`satisfies` then runs the specified `test`, the analytical part of typing.»
- :1428 «Compilation | Check the affected calls and their data; cache `satisfies` results. Run specified `test` checks
  in the build-test phase.»
- :1443 «For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the
  interpreter, which calls native methods where they exist … A required `test` returning 0 stops the build.»
- :1466 «`test` belongs to Consumer, or to `requirement` when Consumer is omitted. Multiple tests run in order. The
  first 0 stops the check; success requires every test to return 1. Expected failures use `catch`; an uncaught failure
  does not become a successful check.»
- :1468 «A stored `test:` form remains data. It runs for the corresponding `satisfies` check or in the build-test
  phase. A nested Consumer owns its own tests; reading the graph does not run them.»
- :3774 «`sys.check`, `sys.checkL3` and `sys.translate` do not launch the application, computed initializers or `test`.»
- :3802 «Tests follow their ordinary method and call contracts; this is not a recursive search that executes every
  DATA `test`. A failed test stops machine installation but does not roll back effects of already executed test code.»
- The author, 18 Dec: «самосборка подразумевает test интерпретатором».

## What a `test` is when a program is translated

A `test:` form is DATA: a Frame headed `test` whose fields hand the checking Structure by a reference
(`test: op @checkIncrement`). It belongs to its Consumer, the expression that uses the supplied value. The native code
of the program holds nothing of it: compiled L2 makes «no subsequent automatic `satisfies` call» (:1429).

## Which tests run, and when (D, mine, from :1428, :3802 and the reach of a unit)

**The tests of the calls being compiled, and no others.** The unit is the code of S and what its calls reach
(SYS-COMPILE-ONE-STRUCTURE-20261223.md); a `test` that stands at a Consumer the walk comes to is «required»; a `test`
in DATA that no compiled call uses stays data (:3802, «not a recursive search»).
**After the L1 and the C are written and before any machine compilation** (:1443): so only where stage 2 gave no
error. `sys.translate` runs none (:3774); `sys.compile` runs them.
Each is an ordinary call made by the interpreter on the graph being accepted: the checking Structure, the candidate as
its argument, the result 1 or 0. Tests of one Consumer in their order; the first 0 stops that check (:1466). The
result of a check is kept for the same pair and not asked twice (:1428, «cache»).

## What a failed one does

«A required `test` returning 0 stops the build»: the answer of the translation carries it among `errors`, with the
test and the call it belongs to, in words of its own («a `test` of the program answered 0»), and no machine code is
made. An uncaught failure thrown by a test is the same (:1466). What the test's code already did is not undone
(:3802); in the tool that is the interpreter's own arena, given back at the end.

## What exists, and the slices

Today the walk KNOWS the form (`state_cell_check_to_int\form`, walk.lm2:328-345) and refuses the method that holds it
as not written, «test (a check that the build-test phase would execute)» (:3509, :4789). `interpreter.lm2` has no word
of `test`. So:
1. The walk records the test with its Consumer into the answer's list, writes nothing for it into the C, and no longer
   refuses the method. Proof: a method with `test: op @check` translates, and its C is the C of the same method
   without the line.
2. `sys.compile`, after stage 2 without errors, hands the list to the interpreter; a check that answers 1 changes
   nothing. Proof: the case runs; `sys.translate` of the same source runs no test (a check with a visible effect
   shows it).
3. A check that answers 0, and one that throws: the build stops with the test named. Proof: two cases, each `errors`.
The interpreter is called for it as its own checks call it today; when the services are divided into Threads it is
the interpreter's Thread, given the graph by the copier. Native methods «where they exist» are none for a program in
AOT, so every call of a check is interpreted; calling a native body comes with slice 2 of the interpreter (the
generated thunks) and is not needed here.

## Not decided here

Whether a `test` whose checking Structure the interpreter cannot yet run (a form it refuses) stops the build or is
told as «not interpreted yet». I take the second, with exit 15 and not 11: the program is not wrong, the kernel is
not ready (D, mine).

## The author's own words (finder, `dev/k3-work/finder/TEST-PHASE-AUTHOR.md`, main 9dcfe3573)

- Current journal: LMX_blog/2026-12-16-checks-no-more-than-jvm.md:17 «Поэтому test прогоняется перед компиляцией (L2 в
  первую очередь)»; 2026-12-18-names-only-in-tool-threads-native-default.md:7 and :51 (the interpreter is needed first
  of all for `test`); 2026-12-05-satisfies-and-conversions.md:7 (`test` is the «analytical» part of `satisfies`).
- On a failed test he spoke only in the journal removed on 2 December: «если test дает ошибку то сборка не
  принимается», «ошибка test и компиляции нет» (2026-11-18.md:314, :352), and «сразу прекращаем» for the first 0
  (2026-11-13.md:91). The book says the same (:1443, :1466), so the page stands.
- **«Which tests run» is the book's, not my D:** html :2519 «The test phase executes reached checking expressions and
  calls they explicitly make. It does not recursively run every `test` in DATA». The removed journal had «все test
  давай будем прогонять» (2026-11-18.md:314); the book is later and is what holds.
- The word «required» for a test is the book's (:1443, :3803); no sentence of his has it. I read it as «reached».
- Removed journal, a direction the page already follows: the interpreter «стартует на чистом графе … все проверки
  делает по ходу выполнения» and builds nothing before it starts (2026-11-18.md:333).
The book's lines after 11.1 have moved by 5 since this page was written: :3774 is now :3779, :3802 is :3807.

## The candidate of a check, and the pair that is kept (23 Dec, on Astra's review, section 2; D, mine)

Astra's probes on `test_in_data`: declared 3 and passed 0 passes (tool 0, program 0); declared 0 and passed 3 stops
the build (16). Both are wrong the same way: the check is run on the declared value whatever the call gives.
The book: «**Consumer** is the expression using the supplied value» (:1322); «`satisfies` passes the candidate to that
Structure … the checking method receives an ordinary argument under its contract» (:1462); «Compilation | Check the
affected calls and their data; cache `satisfies` results» (:1428); «Compiled L2 | No subsequent automatic `satisfies`
call» (:1429).
So:
- **The candidate belongs to the CALL**: the actual where the call gives one; the declared value only where the call
  leaves the input out.
- **The pair that is kept is the form with the candidate's cell**, not the form alone: two calls of one method with
  different actuals are two checks; the same form with the same cell is asked once.
- **A candidate known when the program is translated** (a constant actual, or the constant declared value of a
  left-out input) is checked in the build-test phase. **One known only when the code runs** is not checked by the
  build; compiled L2 then checks nothing by itself (:1429) and the interpreter checks when it reaches the call.
- By this `testoverride` (declared 3, passed 0) stops the build and `testoverrev` (declared 0, passed 3) passes.
Simple parts: the two probes as cases, and a third with two calls of one method, one passing and one not.
