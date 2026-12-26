# Leak set of 222 (mac-haiku) — the state of the proofs

The base is the join of 222: `dev/k3-work/opus/join221/kernel.patch` (origin/main, 08887e3b09) laid over a clean copy of
`lmx-dev/kernel-3` of 700447ced0; the seed of origin/main makes generation 1. Nothing is laid over the shared checkout.

## The edits

`apply_222.py` lays eleven edits over seven files, every old text checked once before anything is written:

| row | file | what |
| --- | --- | --- |
| R01 ×2 | l1_graph.lm2 | `signs` freed in `operation_release` and when the list does not open |
| R02 | walk.lm2 | the failure branch frees `ops` (when not 0) and `block`; the 12-line patch is `walk-222.patch` |
| X1 | l1_unit.lm2 | `checks` freed before `places` |
| X2 | l1_receivers.lm2 | `out` freed before the two refusals of `scalar_unit_text` |
| R03 ×3 | catalogue.lm2 | `failed := 1` instead of the early returns, one cleaning |
| R04 ×2 | reader.lm2 | the early return removed, `state\template` released once |
| R10 | interpreter.lm2 | at the one end of `run`: the pairs of `kept` (`state\codes[i]`), `state\codes`, `state\bound_cells`, `state\supplied` |

R10 is opus's decision (26 December). The join (`kernel.patch`) keeps `interpreter.lm2` as it is; R10 is applied only in the
copy made for the proofs.

## The proofs so far (product 2 of each generation; the generations are equal in both cases)

Peak memory of the letter meter (`meter/meter_200.lm2`, `meter/meter_2000.lm2`: 200 and 2000 interpreted runs of one method
that makes a piece, handed to a compiled method), `/usr/bin/time -l`, macOS:

| | 200 runs | 2000 runs | growth |
| --- | --- | --- | --- |
| before (join, no edits): peak footprint | 155.6 MiB | 173.5 MiB | +17.9 MiB |
| before: max resident set | 151.2 MiB | 174.4 MiB | +23.2 MiB |
| after (join + 11 edits): peak footprint | 152.5 MiB | 152.8 MiB | +0.3 MiB |
| after: max resident set | 129.5 MiB | 152.1 MiB | +22.6 MiB |

The footprint is level after the edits. The maximum resident set still grows by about the same amount in both cases, which the
pieces do not explain: it is open (allocator retention or another growth), not claimed as fixed.

The rows (`rows/`), run on the join before and after:

| row | before | after | what it shows |
| --- | --- | --- | --- |
| row 1: a block handed by an interpreted run to a compiled method, which calls it twice | 0 | 0 | the piece is used twice inside the compiled call |
| row 2: an inner run inside the outer one; the outer piece used after it | 3 | 3 | the outer result 102 is right (the outer piece is used after the inner run); the inner value is not (see below) |
| row 3: every way out of `run` (normal, refusal, uncaught failure), each after a piece | 0 | 0 | the three texts give what they should |

Block counts (`leaks --atExit` on product 2 translating the kernel): queued in the window (60 minutes), not yet read.

## Open: the inner run's value (not caused by the leak set)

`debug/` holds the cases. The value that a nested interpreter run gives back is wrong only when the run that starts it is
interpreted:

| case | exit | expected | what it is |
| --- | --- | --- | --- |
| `field_plain.lm2` | 57 | 57 | a field written and read in a plain group |
| `field_with_input.lm2` | 57 | 57 | a field of a group with a bare input, written in compiled code |
| `nested_direct.lm2` | 57 | 57 | the nested run called from the probe (no outer run) |
| `compiled_row2.lm2` | 57 | 57 | the outer run compiled: `nest` (compiled) runs the nested run, the piece used twice |
| `interp_nested_nopiece.lm2` | 122 | 57 | the outer run interpreted, calls compiled `nest0` (no piece), which runs the nested run and keeps its value in a field |
| row 2 (`rows/r10_row2_inner_run.lm2`) | 3 | 0 | the same shape with the piece: the inner value reads as 56 |

`interp_nested_nopiece.lm2` (no piece) gives a different exit on each product, which is what a value read from freed or
uninitialised memory does: 122 on run92 (220 with L2, no leak edits), 234 on the join without edits, 138 on the join with the
eleven edits. The expected exit is 57. The failure is there without the leak edits, so it is not caused by R10.
Row 2 itself exits 3 on both joins. Its debug variant (`debug/row2_value.lm2`, the inner value as the exit) gives 106 on run92 and
on the join with the edits, i.e. the inner value reads 56 there.
The nested run's value is wrong only when the run that starts it is interpreted; from a compiled outer run, or called from
the probe, it gives 7. Not diagnosed: the next step is the result path of a run started inside an interpreted one
(`Interpreter\arena_group_method_arguments_result_rule_to_int`, the copy of the result at the end of `run`).
