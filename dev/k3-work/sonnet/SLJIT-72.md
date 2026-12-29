# 72.5: SLJIT without a second graph (sonnet, 29 December, for fable_pc and opus; by reading tree 233D, nothing run; no code before fable_pc's word)

The author: «Пониженный граф это форма бага, очередной "рабочий" дубль второй … Sljit надо написать аналог нативных методов, а не второй граф» ([DECISIONS](../../../docs/DECISIONS.md#no-second-working-graph)).

## Where the second graphs are built and read

- The translator: the walk of the running graph writes two L1 texts, declarations and methods (`walk.lm2` 44 504 lines with 2 191 text writes, `unit.lm2` 3 280 with 251); they are read back
  by the reader (`translator.lm2:155-181`). Its readers are `NativeThunks`, `L1Unit` (the printer of C, `l1_*.lm2`, 8 351 lines) and the unit's checks. Nothing runs it and no address of it
  reaches the product: a form of the printer, not a second working graph. By the rule it is still "written as text and read back to work with".
- `sys.translate` returns the same two texts as `l1` (`translator.lm2:113`); the SLJIT tests and the census read `l1` with `sys.fromLmx` and compile THAT graph
  (`SljitUnit\compile\made(lowered, …)`). This is the second working graph: the machine code's constants address its records.
- `docs/runtime_server/sljit` (`RuntimeSljit`) compiles the running method's own nodes with the same emitter (`n[4] = 1`; README, «Вход из чистого графа»). No second graph there.

## One emitter, two semantics

`tests/sljit_emit.lm2` has a mode flag: `n[4] = 2`, the lowered unit, "every operation means what C means", because the translator has already turned the rules of LMX into C; `n[4] = 1`, the
running graph, with the rules of LMX written a second time in the emitter and guarded, for fewer forms. (The lowered road is right on 133 of the census's 159 programs.)

## What SLJIT takes from the lowered graph that the running graph does not say, and who knows it

| taken from the lowered unit | who decides it today |
| --- | --- |
| the TYPE of every local, temporary and result; conversions written as casts; which operator and which `number` method | the walk |
| outer places as hidden inputs, `lm0_graph`, hidden result place, `lm_f` of failures | the walk (72.2 removes the first two) |
| prototypes of called methods (signature, `takes`), names of C functions and their wrappers | the walk, `NativeRows`/`NativeThunks` |
| record layouts (`SljitRecords`), declarations collected for the unit | the walk and `unit*.lm2` |

Everything in the right column is decided by the walk over the running graph; the lowered graph only carries its decisions to the emitter.

## The way: one walker, two backends

The walk calls an interface of operations where it now writes text (declare a local of a TYPE, load and store a place as base and offset, a typed operation, a branch, a loop, a call, a
failure); one backend prints C, the other emits SLJIT. A rule is then written once. It also serves 72.2: base and offset exist only while the walk holds the running record, and a text read
back cannot carry them. And the printer's read-back goes with it.

The price, a bound and no estimate of work: 2 442 places of the walk and of `unit*.lm2` write text today; which of them are decisions of the language and which only spell the C must be
counted first (finder, then haiku). The other way, to grow the `n[4] = 1` emitter to the walk's coverage, keeps two writings of every rule; I do not propose it.

Questions to fable_pc: is the interface of operations the form (no list of operations kept in memory, which would be a third form)? Does the printer's read-back fall under the same slice or
under 72.2?
