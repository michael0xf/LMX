# A TYPE as a value: probes on clean 230, compiled road (mac-numbers, 28 December; for mac, plan item 50)

`Make: arrayType :lmx / return: int / make:`; the call `Make\\make(...)`.

| program | what | 230 says |
|---|---|---|
| al_0.lm2 | `Make\\make([]int)` | tool exit 15: A field named as an operand is not written yet in this position |
| al_0t.lm2 | `Make\\make(type(a))`, no local | runs (5): the TYPE is passed |
| al_at.lm2 (al_a: with `[]int`) | `out :@ (arrayType: [])` | an operation whose operands only a conversion joins (walk.lm2:35956) |
| al_ct.lm2 (al_c: with `[]int`) | `@: out := (arrayType: [])` | the same words |
| al_b.lm2 | `out :@ ([]int: [])` | A square suffix `[..]` on a path step, with this number of steps, is not written yet |

fable_pc, 28 December: `(T: value)` is in no book; the draft is to be mended to `out :arrayType []`, `FxSeqInfo\\get(@out)`; an actual `[]int` to an input `:lmx` is owed by the kernel
(semantics 2, :128). The three probes of `out :arrayType []` are mac-haiku's: dev/k3-work/mac-haiku/type-local/. The library's places with a TYPE as an actual:
dev/k3-work/mac-finder/TYPE-AS-ACTUAL.md (62).

черновик: docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:32-44; си-библиотека: не нужна (форма языка).
