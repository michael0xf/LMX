# Root turns, slice 2: the tests and the program (haiku, 23 December 2026, for fifth)

Tree: main at 8289933db (the commit of 20:23) with fifth's kernel files `dev/k3-work/fifth/root-turns/kernel/stub.lm2` and `unit.lm2` laid over
`lmx-dev/kernel-3/kernel/`, and the tests of this folder laid over `tests/`; the acceptance table is main's with the three rows of
`acceptance_rows.tsv` (the rows of the same name replaced). `rt_setup.sh` makes that tree (in WSL, under /tmp, not kept here).

## The changes

- `endturn_deep.lm2` (was: a root `sys.endturn()` three calls deep, answer 0). The first turn is as before: it sets the place `EndturnState\turns` to 1
  and calls the chain; `sys.endturn()` ends the turn, so no `c.exit` after a call is reached. The next turn begins at the entry, which answers 0 at once
  because `turns` is not 0. The state is a module outside `immutable:` (the form of `ToolBuild` in the probe), with one place.
- `endturn_past_catch.lm2` (the same pattern): the first turn calls the failing method as before (its `sys.endturn()` is not met by the catch, so the
  handler is not entered); the second turn answers 0 at the entry.
- `root_turns_three.lm2` (new; «1. turns of the root»): the place counts 1, 2, 3; each turn before the third ends with `sys.endturn()`; the third turn
  returns the count, so the program ends with **3**.

## Generations of the tree (`fast_check_wsl.sh rt202311`, the log `/tmp/k3-coder-fast-rt202311/log`)

- Generation 1: the tool that stands (the j156 run's generation 3, its binary and its text, without its C beside it).
- Product 2 (b/3) and product 3 (b/4): the same C (sha256 298a7104…, 3136967 bytes) and the same text (d7c3c8ed…). **Generations equal** (the fixed point).
- Product 1 (a/2) differs from product 2 in 2227 lines of C: the change alters what the translator writes.

## Acceptance by product 2 (the new translator, b/3)

| case | expected | result |
|---|---|---|
| endturn_deep | 0 | PASS |
| endturn_past_catch | 0 | PASS |
| endturn_not_reached | 9 | PASS (unchanged test) |
| root_turns_three | 3 | PASS |

## Regression: the other table cases that call `sys.endturn()` in a root method (acceptance by product 2, `acceptance_by_tool_wsl.sh`)

| case | expected | result |
|---|---|---|
| interpreter_check | 0 | PASS |
| turn_lent | 0 | PASS |
| turn_lent_root | 0 | PASS |
| mail_admit_ends (the original test) | 0 | **FAIL exit 1**; the state version below passes |

`mail_admit_ends` (`tests/mail_admit.lm2`, method `arena_payload_model_answer\ends`): `sys.endturn()` at line 71, then `return: 1` at line 72.
Under the new turns the next turn runs the method again and returns 1; the test expects 0 (the turn that ended).

Fixed here with the same state treatment (fifth's request): `mail_admit.lm2` in this folder is the base file of 8289933db with two insertions made by
`make_mail_admit_state.py`: the module `MailAdmitEndsState` (outside `immutable:`, one place `turns`) and three lines at the entry `ends`. The first turn
is as before (its question and the `sys.endturn()` of the asked method); the second turn answers 0 at once. Its four rows PASS on the same tree and tool
(`mail_admit_run.txt`): `mail_admit_ends`, `mail_admit_posts`, `mail_admit_takes`, `mail_admit_skips`, all expected 0.

## Files

- `endturn_deep.lm2`, `endturn_past_catch.lm2`, `root_turns_three.lm2`: the tests (the two endturn tests are the originals with the state added).
- `acceptance_rows.tsv`: the three rows.
- `rt_setup.sh`: makes the tree and the generation-1 tool folder in WSL.
- `mail_admit.lm2` (the state version of `tests/mail_admit.lm2`), `make_mail_admit_state.py` (makes it from the base), `mail_admit_run.txt` (the four rows run).
