# Nested-run value (R10 row 2, debug program): cause and evidence (26 December 2026)

## Cause, as now agreed (opus with fable_pc, LMX_semantics :912)

A called Structure runs its own body as CODE; its parent describes the result. So a `return: int`
written as the first line of the body of `nested` is a return ACTION that gives a TYPE, not a
number. Where a number is wanted (an assignment, an operand) the call is refused by words (11,
both roads). As a statement the call is valid and does nothing.

The probe called `PieceRow2\nested()` in a value position, so its garbage came from the interpreter
returning a value nobody wrote. The "no code of its own" words I first proposed are withdrawn.

## Decision (fable_pc, relayed by mac-opus, 26 December 2026)

A call runs the called Structure's own body (LMX_semantics :912); a `run:` member is not required,
so there is no refusal for its absence. A `return: int` inside the called body is an action that
gives a TYPE; where a number is wanted it is refused by words (11), on both roads. mac-sonnet makes
the one mend and its rows. My 222 scenario does not change because of this decision.

## Correction on my earlier measures

The joins I measured before (join222, join8b) were built with `git apply` run inside the repository's
folder. That skips the files outside the current folder and exits 0, so the patch of 221 never landed:
those "joins" were the base 700447ced0 (and for "after", that base with the 222 edits). Their numbers
are void. The base now is kernel 221 on main, commit 18faae8e54 (opus: byte for byte the join of 221 with
aimed-last, `dev/k3-work/opus/join221/kernel.patch` at 8b3d2dcbf3 plus `dev/k3-work/texts/aimed-last` at
6772080dcb). I compared the kernel folders myself: identical. The 222 script's eleven edits apply on
that base with unique anchors (checked on a scratch copy of 18faae8e54; a second run refuses, nothing written).

## Where the interpreter gives the unwritten value

`interpreter.lm2`, the `answered:` handler of `return:` (state_slot_to_int), join of 8b3d2dcbf3,
line 6325 (right after `result :@StaticValue state\result`), before the Array branch:
the operand `int` goes to `computed` (line 6350); it leaves the answer as known with a garbage
magnitude and a TYPE pointer (trace on the base 700447ced0: flow 0, answer state 1, magnitude
4343030360); the copy at line 6353 hands it on as the result, so the caller takes it as a number
(trace: flow 1, rule none, magnitude 49848906).

One mend, placed for mac-sonnet (the translator road is theirs too): when the operand of the return
action is a system TYPE name, the action gives no value (fill result with none, return returned).
Value positions then refuse with the existing words "a call that gives no value is used as a value";
a statement stays valid. Checked in C on the base (the mend inserted by hand in the case C, probe
text unchanged):

| position | before the mend | with the mend |
| --- | --- | --- |
| value (`Nester2\inner := PieceRow2\nested()`) | flow 1, magnitude 49848906, no refusal | flow 2, "a call that gives no value is used as a value", exit 255 |
| statement (`nest0: PieceRow2\nested()`) | valid | valid, exit 50 |
| value from a run that ends without return (`Nine\run()`) | refused by words (flow 2) | (unchanged) |

Not covered: TYPE names declared in the group (is_type); mac-sonnet tests that form.

## Evidence on the probe (exit codes)

| program / call | base 700447ced0 (plain220) |
| --- | --- |
| debug probe, value position (malformed) | 74 (other builds 122, 138, 234) |
| `nested` returns 7 with no call | 138 |
| `nested` body = `return: 7` only | 26 |
| `nested` sets a field, called as a statement | 50 (valid, does nothing) |
| call names the run member (`nested\run()`) | 57 |
| row 2 with the code under `run:`, call `nested\run()` | 0 |

Other checks: zeroing `state->answer` right after its allocation changes 74 to 42 (not a refusal):
the unwritten value also comes from `computed`, so one line at the allocation is not the mend.
`-ftrivial-auto-var-init=zero` gives 70; MallocScribble gives 74; ASan on the probe hung without output.

## 222 set (opus's list: the ten edits, R10, the 12 lines, the rows, the meters)

- `apply_222.py`: 11 edits over the join: R01 x2, R02 (the 12-line walk patch, one of the ten), X1,
  X2, R03 x3, R04 x2, R10. It contains NO edit of `answered`; that mend is mac-sonnet's.
- Rows installed in the join's tests: r10_row1, r10_row2 (the `\run()` form), r10_row3, meters
  200 and 2000. Acceptance lines for the table: `ACCEPTANCE-ROWS-222.tsv` (not written into the table).
- The debug probes and the withdrawn R11 words are in `debug/` (`r11_withdrawn_words.lm2`) for the record.

## Open items

- The one mend in `answered` (mac-sonnet), then their rows for both roads.
- Leak counts and peak memory at 200 and 2000 letters: measured, see `MEASURES-222.md` (before 800 and 8000
  blocks, after 0 and 0; the last block per run was the asked-calls table, now freed in R10's cleaning).
