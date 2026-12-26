# Nested-run value (R10 row 2, debug program): cause and evidence (26 December 2026)

## One sentence

The probe called `PieceRow2\nested()`, a method whose code sits directly in its body
instead of in a `run:` member; the interpreter does not run such a body and the call gives
back an answer that no code wrote (garbage that differs per build), where it should refuse.

The nested run itself is correct: when the call names the member that holds the code
(`PieceRow2\nested\run()`), the interpreted outer run gets 57 on the base and on both joins.

## Line

- Probe, row 2: `rows/r10_row2_inner_run.lm2` line 14 (`Nester\inner := PieceRow2\nested()`) and
  the `nested:` block (lines 67-75), whose code is not under a `run:` member.
- Debug program: `debug/interp_nested_nopiece.lm2`, the `nest0` line and the `nested:` block.
- Interpreter line where the unwritten value is read: NOT pinned yet (see open items).

## Evidence (exit codes; expected 57 for the debug program, 0 for row 2)

| program / call | base 700447ced0 (plain220) | join plain | join with leak edits |
| --- | --- | --- | --- |
| debug, call `nested()` (malformed) | 74 (other builds gave 122, 138, 234) | - | - |
| `nested` returns 7, no call (`nested_const`) | 138 | - | - |
| `nested` body = `return: 7` only (`t1`) | 26 | - | - |
| `nested` body sets a field, called as a statement (`disc_side_effect`) | 50 (body did not run) | - | - |
| call names the run member (`t7`) | 57 | 57 | 57 |
| row 2 with `nested` code under `run:`, call `nested\run()` | 0 | 0 | 0 |

Other checks on the base (plain220 case):
- `-ftrivial-auto-var-init=zero` on the malformed program: 74 -> 70 (locals depend on stack contents).
- `MallocScribble=1 MallocPreScribble=1`: 74 (the value is not freed memory).
- ASan/UBSan build of the malformed program: no output and no exit within 10 minutes (killed).
- Zeroing `state->answer` right after its allocation: 74 -> 42, still not a refusal. The unwritten
  value also reaches the caller's result cell, so one line is not the mend.
- Interpreter test `interpreter_method.lm2` calls `Group\method\member(...)`, the member holding the code.
- Translator compiles the malformed shape (`nested_direct`, 57 from C), so translator and
  interpreter disagree on it.

## Proposed mend (for opus to decide; not applied to the kernel)

1. Probe: row 2 and the debug program call `\run()` on the member that holds the code. Done here
   (`rows/r10_row2_run_member.lm2`); exit 0 on the base and both joins.
2. Rule decision: a call whose target has no `run:` member (code not under a member) must refuse
   with a fixed message, in the interpreter, and the translator must refuse the same shape. Until
   the rule is approved, the malformed call returns garbage in the interpreter and a value in C.
3. A negative control row for (2) would expect a refusal and is not written yet.

## Open items

- Interpreter line that reads the unwritten answer (not pinned).
- Leak counts for the meter binaries (block counts before and after at 200 and 2000 letters): not run.
