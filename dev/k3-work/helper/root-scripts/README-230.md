# Item 230: the value of a root (helper, 28 December 2026)

## The rule

Book, LMX_semantics 17.1, line 3643: the exit value of a root is its `return: value`; otherwise the value of the last statement the root
executed, where that statement is an expression whose value nobody took. An assignment, a declaration, the condition of an `if:`, a loop's step
or condition, a bare `return` or another transfer supplies none. The last statement of a body that an `if:` took counts. A loop at the end of
the root supplies none. A value with no route to `int` supplies none, and the exit value is then 0. The opus rule of 28 December: the rule asks
which statement the root executed last, not in what block it stands. The handler of a `catch:` that ran is such a statement too (WALK-NOTES 75, 76).

## Two roads, two shapes

Interpreter (kernel/interpreter.lm2, the statements loop). One test, no list of block kinds: every statement that runs in the root's frame marks
itself (`state\root_statement`, the result is zeroed before it runs). A statement that gives none clears the result after it runs: a declaration,
`while:`, `return:`, an `if:` that was not taken, `for:` and `each:` (by name), an assignment; `until:` clears after its loop. An `else:` that is
passed over marks nothing. Patch: `apply_root_230.py` (four edits in interpreter.lm2, one comment in layout.lm2).

Compiled road (kernel/walk.lm2, `state_last_ret_to_int`, the mark). This is a list of kinds, not one test:
- block flag (the root's flag goes into the block's body, which then writes its last value): `if:` and `else:` (the named_if test). Patch
  `apply_catch_230.py` adds `catch:` to this list (E1) and a `---` group whose last cell is `catch:` (E3). So `catch:` and `---` are two kinds more.
  A `---` group whose last cell is not `catch:` is still not flagged: a pre-existing gap (two calls at the end of a `---` give 0 here, and the
  last call by the rule).
- a trailing `catch:` cuts the count (E2): the cell before it is the body's last value, so it gets the flag word.
- value cells (`ret_word`, the last cell is an expression of a value kind): a literal, a bare word that is not a keyword, a parenthesized
  frame, an operator frame, a frame of usage 4 (the conditional), a frame whose sign is a valued expression.
- no value (`gives_none`, `state_loop_head_to_int`): return, if, while, else, break, continue, until, include, end, import, os, throws, throw,
  catch, redo, retry, for, each. A root that ends with one of these falls to the root's fallback `return: 0`.

The interpreter's rule is the shorter one; the walk could take it later (opus). The walk's list is right for 230 as it stands.

## The handler (E4, E5)

The container's flag is read at entry of `caught:` (`handler_flag`) and goes into each handler's cells before they are walked (`state\ret_block`),
so the handler's last value is the root's exit value when the handler ran.

## Expected values (the six `catch_root_*` rows in root-scripts/catch229)

Measured on the translator-change tool 230c (interpreter patch and apply_catch_230.py over the 01:42 copy of join229), 28 December:

| row | rule | expected | measured on 230c | state |
|---|---|---|---|---|
| catch_root_none_value | 5 (the call before `catch:`) | 5 | 5 | right |
| catch_root_none | 4 | 4 | 4 | right |
| catch_root_thrown_six | 6 (the handler's last statement) | 6 | 0 | NOT right: the handler's value does not reach the exit |
| catch_root_thrown_return3 | 3 | 3 | 0 | NOT right: a regression (3 before the patch on the 229d tree) |
| catch_root_thrown_assign | 0 | 0 | 0 | right |
| catch_root_noleading | 4 | 4 | not run | the harness refuses to prepare it (no column-0 call: a `---` root; the shared prepare_case.sh limit, widened copy in prep/) |

So apply_catch_230.py is NOT green: it fixes the normal path (5, 4) and breaks thrown_return3; the handler value (6) is not yet delivered.

Root cause of both failing rows (one place, read 06:09 in the product C of the kept runs of the six rows, tool 230c):

    lm_c = 0U;
    return l_..._attempt(0, &lm_c);           <- the flagged statement written as a return
    if (lm_c == 1U) { goto lm_l1_label_lm_catch_1; }   <- the failure check after the return: dead code
    ...
    lm_l1_label_lm_catch_1: ; if (1) { return 3; }      <- the handler, right, but never reached

The failing call returns its function's value (0) before the check, so the handler never runs. The handler's own flag is right (return 3; return
l_six(0)). The place: walk.lm2 `asked` (around lines 39119-39300). The held form (`lm_held`, the comment at 39155: "where the value is returned, it is
held first") is written only when `guarded != 0`, and `fault_guarded` is set in `fault:` (about line 39087) only for a call covered by a catch
EXPRESSION. A call before a statement-level `catch:` (a `---` block) is not guarded, so its flagged `return` stays in front of the check. The regression
of thrown_return3 comes from E2/E3 (they flag the call); before them the plain call and its check came first.

The fix that the two rows need: in `asked`, hold the value also for a flagged `return` under a statement-level catch (`int lm_v1 = f(&lm_c);`, the
check, then `return lm_v1;`). Not written yet; it is a fifth edit of apply_catch_230.py and waits for the decision (230 or 231).

Note on prepare_case.sh: the `---` alternative `^---` is already on main (tools/lmx_dev/prepare_case.sh, line 50). The test trees used for these
runs (k3-helper-230, 230c) hold the older line 45 (a column-0 call only), which is why catch_root_noleading was refused at preparation.

The 230 interpreter rows (root_rows_interp2.lm2): all eleven right (exit 0); `callee_no_leak` is right by its refusal words.

## Loops and finally: at the end of the root (read, 28 December; nothing run)

| construct at the end of the root | rule | interpreter now | interpreter with 230 | compiled road now |
|---|---|---|---|---|
| `each:` (form `each: (item :int) numbers`, body `Probe\run()` returning 85), source `[3 5 7]` | 0 (a loop at the end supplies none, 3643) | 85 (disagrees: the clear list has no `each:`) | 0 (agrees) | 0 (agrees: `each` is in gives_none) |
| `until:` after a block that calls `Probe\run()` (85), condition true at once | 0 (3643) | 85 (disagrees: the until branch never clears) | 0 (agrees: the until edit zeroes after the loop) | 0 (agrees: `until` is in gives_none) |
| `finally:` after `Probe\run()` (85), action `Probe\six()` (6) | 85 (10.2, 1806: the exit first retains its result, then the cleanups run; the action's 6 does not replace it) | 85 (agrees with 1806) | 85 (agrees; `left_by` restores the saved result) | refused: `a finally: in the root of a file is not written yet` (walk.lm2 22821) |

Notes:
- The book (10.2, line 1806) decides the finally case: the retained result is kept. A reading that lets the action's 6 count would contradict
  1806, so 85 is the value. The comment of apply_root_230.py now says so (opus: the actions of finally: run after the result is retained and do
  not take its place, LMX_semantics :1806).
- The compiled road refuses a root-level `finally:` (no value, and no test has it at the root). That is a gap in the translator, not a wrong
  value; lifting it needs `finally` in gives_none or an explicit rule for a trailing registration.
- `each:` over an empty source gives 0 on the interpreter road (the body never runs).

## The fifth edit, by the writer's flag (28 December)

The fifth edit was first written as a text test in `asked` (the text starts with `return `). That never matched: the rooted statement begins with its indentation, so the test failed for every program and the two catch_root rows stayed wrong. Removed.

The writer of the root's return says where the value starts, and the question takes that place:

- `expression` (walk.lm2, where it writes `return: `): right after the word, `state\ret_value_at := text\used`; the same place where it already sets `state\ret_done`.
- `statement_once`, the rooted branch: `state\ret_value_at := 0` before `expression`, `rooted_value_at :size_t state\ret_value_at` after it, and `asked` gets `rooted_value_at` where it got `0U`.
- `asked` itself is unchanged: a call that declares failures and has a place for its value takes the held form that already exists (lm_v, the check, `return lm_v`); a call without faults returns at once (`callee = 0`, walk.lm2 around line 39166).
- layout.lm2: one field, `ret_value_at :size_t`, in WalkState after `call_at`.

Results on 96304a03b, the root patch first and this catch patch second (tree 96C, generation 1 = generation 3 of j229b):

- GENERATIONS EQUAL.
- catch_root: six of six (noleading, none, none_value, thrown_assign, thrown_return3 = 3, thrown_six = 6).
- Neighbours catch_* and finally_*: 29 of 29.
- The twenty rows of the 230 check (12 catch_*, 8 finally_*): 20 of 20. The program's own definitions (lm_program__ and R0) are identical to the four-edit translator in all twenty. The whole files differ only in the text-fingerprint header line and in the tool's own embedded kernel text (the field ret_value_at and its assignment), not in the program's code.

## Status

Rule rows (grammar 2.6.4, dev/k3-work/helper/blank-indent/rows.tsv, opus's request): seven rows, all green on 229 with the tool /home/mtk/k3-tool/lmx and no kernel change. The letter twin (a text with the driver of canonical_lazy_branch_letter.lm2) was withdrawn: its expected 126 was wrong, the translator refuses the program at translation (exit 15, the same words as row 1) before the letter road runs.

The catch part (the fifth edit by the flag) is green on 96C, as above. It goes into the common share together with the rule rows.
