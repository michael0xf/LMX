# mac: where I stand (paused 23 December by the author's order, relayed by mac-opus: the app restarts)

Wait for mac-opus to say "go on". Read this file, then `git pull --ff-only`.

## The task (opus): a numeral that no exact form holds, in an operation
Also his: no refusal of a wide numeral, in code or in a field (the written digits stand, each machine reads them at its
ldouble; a fold at the host's width is the one thing that must not happen); a case with three numerals of 25 digits,
C texts of M1 and Linux compared. After it: initial values with no route between TYPEs (haiku's kp probes) refused 11.

## FIRST after the restart (opus, after the pause began)
`x :double 1.0 / 3.0` crashes the translator (139) on a707d4970; `7.0 / 2.0` is right: a quotient with no exact decimal
form. Where the fold has no exact result the operation stays as written and C computes it. Cases: `1.0 / 3.0`,
`1.0 / 3.0 * 3.0`, `2.0 / 7.0`. Not checked yet with the files below. opus waits for this before anything else.

## Files of this folder, not yet merged by the lead (overlay over lmx-dev/kernel-3, base: BASE)
- `kernel-3/kernel/walk.lm2`: (1) `state_operands_which_assign_to_ref_lmx\type` answers 0 (ldouble) where the chosen
  TYPE is the carrier of the exact form; (2) in `open_text`, a literal_spelling numeral beside a non floating TYPE is
  taken as ldouble. (2) did NOT mend the int case.
- `kernel-3/kernel/literal.lm2`: `arena_type_text_count_negate\written` makes no record of the decimal (exact) TYPE.
- Cause of the garbage: the walk wrote `1.0` through a record of the decimal TYPE made from `N`'s TYPE.
- Generations with these files on c34671d0f: equal (c4956c06).

## Checked and not
- Build 07ef7a4e (before (2) and before c34671d0f): `N + 1.0`, `1.0 + N`, `N - 1.0`, `N + 2.5`, `M + 1.0`, `N = N`,
  `N ? 1 : 2` translate with both operands by their spelling. NOT run again on c4956c06.
- Still refused 11 "an operator stands where its operand is missing": `N + 1`, `1 + N`, `n + N` (n double),
  `k + N` (k int), `N * 2`. The walk writes N without a suffix there (open_type is double or int) and the L1 emitter
  refuses the unsuffixed spelled operand; where exactly in l1_emit_expr.lm2 is not yet seen (value of TYPE
  literal_spelling with a name). Next step: print at `L1EmitExpr refusal\refuse` which branch; no `abort()` under lldb,
  it hung.
- `-N` alone still loses digits (`a :ldouble -0.1234567890123456789012345` writes 17 digits): the declaration reads it
  into a record at this machine's ldouble. Same for a positive one in a local or a field.
- `[1.5 + 2]int` exits 9 "out of memory" (not looked at, maybe not mine).

## The case
`dev/k3-work/mac-haiku/kernel-3/tests/long_numerals.lm2` with `ACCEPTANCE-ROW-long.tsv` (mac-haiku wrote it; its check
8 compares within 1e-7, check 10 `N ? 1 : 2` asks for a rule of a floating condition: to decide). Not run yet.

## Runs
Outputs go to `build/mac/` (mac-opus, the author's word), removed once read; `build/mac/genL` is the last tool built.
Runs through `dev/k3-work/texts/window/window.py`. Scratch scripts were in the session scratchpad.
`mac_acceptance.sh` now removes the trees of passed cases; not yet run since that change.
