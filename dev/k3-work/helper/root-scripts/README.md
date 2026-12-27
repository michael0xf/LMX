# The exit value of the root (helper, 27 December 2026; item 1 for 228)

The rule (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): the exit value of the root is the value of its last statement that is an expression
whose value nobody took. An assignment, a declaration, a condition (`if:`), a loop or a transfer supplies none; a value with no route to int gives 0.

## What is here

- `apply_root_exit.py TREE` — lays the candidate onto the kernel files of TREE (lmx-dev/kernel-3/kernel: interpreter.lm2, layout.lm2, walk.lm2 of the
  227 release) by three steps, each looking for its anchors exactly once (a step that does not find them stops the run, and nothing is written):
  `p1d_patch.py` (the mark of the root's own statement, and its field in layout.lm2), `p1g_interp.py` (the parenthesized call, the clear that keeps the
  value of an expression, the answer of an expression that is no call), `p1h_walk.py` (the translator's `return:` for the root's last expression, and the
  route into int asked as a declaration asks it). Shared on main as 2ba786cfd.
- `apply_root_ternary.py TREE` — the conditional at the root, on a tree where apply_root_exit.py lies (two places, each found once): the conditional
  `c ? a : b` is an unnamed frame of operation usage 4, so the flag set by name never reached it; the last root cell of usage 4 gets the flag, and the
  statement writer sends a usage-4 frame through the expression writer (opus: a share of its own).
- `root-job.sh TAR` — the check of the rows: TAR is a complete tree (lmx-dev with libraries, tools, third_party, seed, src). `APPLY=1` lays
  apply_root_exit.py; `APPLY=1 TERN=1` also lays apply_root_ternary.py; with APPLY unset it is the control (the kernel of the tar as it is). The named
  cases are every row of scripts.tsv plus the two conditional rows and interpreter_check.
- `scripts.tsv` — one line per script: the expected exit (`exit`; `refused:11` for a refusal by words), the interpreter value (`interp`: `value:N`, or
  `-` for no interpreter row).
- `make_rows.py` — writes the scripts into the tree's tests and their rows into the acceptance table and the interpreter check.
- The root scripts (`r_*`, `root_*`, `form_*`, `call_double`, `probe_decl_double`, `probe_local_cfile`).

## State (27 December, 19:00)

Measured on the complete 227 tree (full-227-v3.tar: lmx-dev, tools, third_party from opus's clean tree; seed and src from 7098bae00). Both runs:
GENERATIONS EQUAL, the prepare program built by the given tool.

| case | expected | control (2ba786cfd) | candidate (2ba786cfd + ternary) |
| --- | --- | --- | --- |
| form_tern | 2 | exit 0, FAIL | 2, PASS |
| root_cond_stmt | 2 | exit 0, FAIL | 2, PASS |
| form_tern_fail | refused:11 | PASS | PASS |
| form_fail_plain | refused:11 | PASS | PASS |
| form_incr_post (`x++`) | 7 | PASS | PASS |
| form_addassign (`x += 1`) | 0 | PASS | PASS |
| form_incr_pre (`++x`) | 8 | exit 0, FAIL | exit 0, FAIL |
| interpreter_check | 0 | exit 1, FAIL | exit 1, FAIL |

- Candidate: 26 of 28 PASS. The two reds are one owed item: `++x` (the prefix form, new stored value). The translator gives 0 for it, and the
  interpreter gives 0 too ("another value: 0" in its run.out); interpreter_check fails on that one case only. The `x++` and `+=` cases pass in both.
- The ternary red is gone with the second script; the control shows the same two rows red without it (exit 0 where 2 is expected).
- The walk after the ternary: sha256 e9e8076e027261fc57902ccf0bb23ae1a409e8a44e562239ff75d4a3a0dc9b9f (the tree of the candidate run); interpreter
  444e790c3ed3481a702a756eb9960cac3f9126a3fedb4fb4be0e2e870bcab22d; layout 1c3aeeea6ab35420a317d452b9e6db0476611c532ee8fbe0a8b8259b461a0196.
- The two refusal rows of the table (`form_double`, `form_text`) and `probe_decl_double` stay refused by words, as opus decided.

Not done: the book statements check (books-job.sh) stopped at row 197 of 711 on a preparation error (`no such file or no kernel folder` from
prepare_case.sh); the 196 rows before it are written to its out.tsv. That is a fault of the books layout I packed, not a verdict on the translator.
`(a) := 5` as a statement (opus: for 229). Item 7 (p7e) — not verified.
