# Lower-run cases under the call rule (fable_pc, 16 December 2026)

This note is for [D1 part 2](../sonnet/D1-PART2-PLAN-1216.md). It explains seven cases of
`lmx-dev/kernel-3/tests/lower-run-reference.txt`:

- six cases got new sources, and their stored results stayed the same (slice S2);
- one new case protects the declared values of the exported entry (slice S1).

[lower-run-cases.txt](lower-run-cases.txt) holds all seven as they were handed over. Opus accepted them on
16 December, and they are in the reference file since `c49bd9e90`.

## Six new sources

Each call owns its formals, and every method of one Structure has the DATA of that Structure as its formals.
A write in a sibling method therefore stays in that call. A write from a nested method that does not declare the name
reaches the place of the active outer call.
[The rule and its example](../../../docs/spec/L2_spec_en.md#retained-data-frame)

In five cases a method increments `calls` and its sibling `run` reads it. Under the rule `run` never sees the count.
The sixth case, `recursion_with_a_copy`, reads `n` in a call that gives it no value.

| Case | Stored result | Old source by the rule, `calls` = 0 |
| --- | ---: | ---: |
| `or_stops_at_a_true_left` | 11 | 10 |
| `or_goes_on_at_a_false_left` | 12 | 10 |
| `and_stops_at_a_false_left` | 1 | 0 |
| `and_goes_on_at_a_true_left` | 12 | 10 |
| `named_actual_effect_order` | 0 | 1 |

Do not store the numbers of the last column. With 10 and 0 the two `stops` cases would pass even if the right side were
always evaluated.

A read of a place without a source also gives no number to store. Native L2 makes no check there, and the translator
refuses the read where it knows the fact before emission.
[Native L2](../../../docs/spec/LMX_semantics.en.md#native-l2-addresses) ·
[Sources of a value](../../../docs/spec/LMX_semantics.en.md#binding-autofill)

In the new sources:

- The counter stands in an outer Structure. The counting method is nested and does not declare it.
- The caller supplies `calls` = 0, and `recursion_with_a_copy` calls `n\check(1)`.
- `probe` is the first Structure of a case. The test enters the first `run` it finds at the root, so `tick` or `Counter`
  in the first position would be entered without a value for `calls`.

The five counter cases need the lexical places of S2. They do not need the deferred cells of S3.

## The declared value of the entry

An exported entry receives no actuals, so a declared value is the source of its place. Today the entry calls
`init_Frame_N\init`, which writes these values. A record that is only zeroed would lose them without a refusal.
The present cases do not show the loss. `declared_value_in_the_entry` does: its `x :int 5` must give 5.

## How this was checked

The first check ran on Windows with the Python bootstrap of `ac4c717be` and gcc 13.1.0. The bootstrap gives every call
its own frame, so its C shows what the rule gives.

1. [call_rule_cases.lm2](call_rule_cases.lm2) holds the old and the new form side by side. It printed:

   ```text
   stored form, calls := 0: 10 10 0 10
   counter in the outer owner: 11 12 1 12
   effect order, own counter: 11, outer counter: 21
   recursion: check(1) 1201, shared(5) 120, fill 11
   ```

   `shared(5)` and `fill` are the two changes the plan already lists: 120 and 11.

2. Kernel-3 lowers the seven ready sources itself. The gate of slice S2, run 20261216-034335, and the later gates pass
   with them. The bootstrap run of the same sources was therefore dropped. [wrap_cases.py](wrap_cases.py) puts a file
   of such cases into one package for a run of that kind.

The bootstrap refuses the old source of `or_stops_at_a_true_left` as it stands: `read of uninitialized place 'calls'`.
