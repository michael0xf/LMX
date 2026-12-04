# Carry regression inputs — SOL-HAIKU-CARRY-NEGATIVE-20261204-24

Read-only audit of `build2/sol-scope-audit-6mQIUJ7R/compiled-args-language-baseline/effect-probe.lm3`, and four separate minimal LMX inputs in this folder. Nothing was built or run. No tracked file was edited. The baseline folder has no run log for `effect-probe.lm3`, only the file itself.

## 1. Audit of effect-probe.lm3

What it covers:
- Entry `Trial` (lines 22–27): `choose(effect())` before a slot replacement `choose[0] := changed[0]`, then `choose(effect())` again. This checks one actual that is a call (producers) and the body count (bodies), with a size_t formal replaced by an int formal.
- Entry `During` (lines 41–44): `toggle()` writes `choose[0]` while it is being evaluated as an actual. This is order-sensitive, because the replacement happens during actual evaluation.

What it does not cover:
- a grouped nested actual (`choose((effect()))`);
- a multi-field group as one actual (`sum2((effect() 1U))`, one actual versus two places);
- short-circuit: a skipped call operand (`1 || effect()`, `0 && effect()`);
- an unused supplied actual, and an omitted computed default that the body does not use;
- the order of two actuals (`two(tick_a() tick_b())`);
- a refusal that must leave the following actuals unevaluated.

Issues found in the file:
- Line 31, entry `Both`: `effect[1] := changed[1]`. `effect` is `fn: effect ()` with no formal, so there is no slot 1 to replace. The entry therefore fails for a reason that is not about carry, and its result cannot be read as carry evidence.
- Entries `Trial`, `Both` and `During` share one file. A refusal at translation affects every entry of the file, so a negative probe must not sit in the same file as positive ones.
- `During` mixes the slot replacement with the actual evaluation. A regression for order should not use it.

## 2. Minimal separate inputs

Each file is run entry by entry (`run FILE 1 ENTRY`). Counters `producers`, `bodies`, `trace` and `result` are kept separate, so an effect and a result can be told apart.

| File | Entry | Expected (before any run) | Basis |
| --- | --- | --- | --- |
| `carry_grouped_nested_single.lm3` | Plain | producers 1, bodies 1, result 3000000000 | control: `choose(effect())` |
| | Group1 | same as Plain | singleton atomic group is transparent: `LMX_semantics.en.md` 331 |
| | Group2 | same as Plain | nested singleton groups, same rule |
| `carry_grouped_multi_negative.lm3` | Flat | producers 1, bodies 1, result 3000000001 | two actuals, two places |
| | GroupMulti | refused at admission, bodies 0, result 0; producers is an observation, not a fitted value | `EXPRESSION_ALGORITHM.md` 6: `f((a b))` passes one multi-field group; `entry_admission_order.lm2` header: each actual is received right after its evaluation |
| `carry_short_circuit.lm3` | Or1 | producers 0, bodies 1, result 1 | `LMX_semantics.en.md` 920: demand preserves short-circuiting; a skipped operand does not run later |
| | And0 | producers 0, bodies 1, result 0 | same |
| | Plain | producers 1, bodies 1, result 4 | control |
| `carry_unused_and_order.lm3` | Defaulted (`ignore_d()`) | producers 0, bodies 1, result 0 | omitted computed default not used by the body does not run: `bind_place_computed_default.lm3` |
| | Supplied (`ignore_d(effect())`) | producers 1, bodies 1, result 0 | supplied actual is evaluated and received at once: `bound_order_axby.lm2` header |
| | Order (`two(tick_a() tick_b())`) | trace 12, result 12 | left to right: `call_named.lm3` header; `bound_order_axby.lm2` header |
| | OrderRefuse (`two(@Box tick_b())`) | refused; trace 0, bodies 0, producers 0 | a refusal leaves the following actuals unevaluated and the body not started: `bound_order_axby.lm2` header |

Points to decide before the expectations are treated as settled:
- `Supplied`: the norm says that effects are not performed eagerly on unneeded occurrences (`LMX_semantics.en.md` 331). The fixture headers say that a supplied actual is received at once. I took the header reading; Codex should confirm it.
- `GroupMulti`: the producer count after a refusal is recorded as an observation, not fixed by the norm.

## 3. Not run

Nothing here was executed. Each expectation above is the norm reading written before a run. Observations must be recorded separately.
