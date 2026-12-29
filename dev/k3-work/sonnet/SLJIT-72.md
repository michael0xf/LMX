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

## For Astra: what of `tests/sljit_emit.lm2` carries over, by line (tree 233D; the code is hers, I check the finished one)

| lines | what | carries over? |
| --- | --- | --- |
| 43-250 | reading a node, scope by place, the kinds of TYPE | yes; `lowered` (217) and `admitted` (229) choose by mode: the `n[4] = 2` arm goes |
| 251-936 | registers, moves, flags, addresses, pack and unpack, casts, reals, fault and fuel exits (by `S4`, :884-906), literals | yes, machine level; `long_numeral` (675) takes a TYPE from the lowered unit |
| 937-1125 | shift, division, power, conditional, linked calls | yes; the checks differ by mode, the arm of LMX stays |
| 1126-2244 | the walk of the grouped operations: expression, binary, local, loops, statement, block, update | this is what must take its decisions from the running graph (the translator's walk); both arms stand in it |
| 2245-2533 | signature, frame, entry ABI | the ABI yes; the TYPEs of the signature are read from the lowered graph (:2338) |
| 2534-2801 | values of 16 bytes, long double | yes, but the literal of a block (2611) |
| 2802-2955 | calls through a reference with a signature | the emission yes; `marked` (2805) reads the signature in the lowered graph |
| 2956-3278 | Structures: paths, the member check at run time (:3077, over live records) | yes; the constants it writes (:3157, :3257) become records of the running graph |
| 3279-4135 | Structures by value and Arrays: shape, copy, bind, guard, coordinates, assignment | yes, run-time checks over live records; constants at :3516, :3804 |
| 4136-4245 | signatures found through imports | yes |
| 4246-4954 | `SljitUnit`: root, queue, prototypes, compile | no, it is built on the lowered unit. Keep the retry with more room (4794-4827) and the call of a compiled method by its row (4523-4778), which refuses owners (:4702) and hands `lm0_graph` on |
| 4955-5098, 5865-5978, 6006-6032 | refusal words, tables, break list, escapes | yes |
| 5099-5549 | calls of C by the product's wrappers | the mechanism yes; which C call there is, the walk must say |
| 5550-5864, 5979-6005 | record layouts and declarations read from the unit's text | no: the running graph's TYPE records hold them |

A compile returns a bare address and there is no record of the code; programs free it with `c.sljit_free_code`. Failures of LMX (`throw`) are not emitted for the unit's own methods: the
exits at :884 are guards by `S4`. `docs/runtime_server/sljit` enters the same emitter on the running method (`block.written`, `n[4] = 1`): the draft to start from, with a second writing of
the rules of LMX in the `n[4] = 1` arms. A way I would look at first: the translator's walk calls an interface of operations where it writes text now (2 442 places in `walk.lm2` and
`unit*.lm2`), one backend prints C, the other emits SLJIT; it also serves 72.2, since base and offset exist only while the walk holds the running record.

**Is `translator.lm2:155-181` a second working graph?** No: nothing runs it and no address of it reaches the product; it is the C printer's input. But it is written as text and read back
to work with, which the rule calls a fault: it goes with the same walker.
