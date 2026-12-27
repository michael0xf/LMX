# The exit value of the root (helper, 27–28 December 2026; item 1 for 228)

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
  statement writer sends a usage-4 frame through the expression writer. Shared on main as ce392bb1b.
- `apply_root_update.py TREE` — the increments `++var`, `--var`, `var++`, `var--` as the last root line, on a tree where the two scripts above lie (opus,
  28 December: "one general question instead of a list: is this cell an expression whose value nobody took, by the TYPE it answers"). Three places, each
  found once: (a) the last root cell that is a frame whose sign is an expression with a value (its TYPE answers a value, its sign is no assignment) gets
  the flag; (b) the statement writer asks the same question for a frame and writes it through the expression writer; (c) the statement form's root
  branch takes an increment that is the root's own statement as the root's result, as a call is taken (the step already leaves the value in the answer:
  the new value for `++var` and `--var`, the value before the step for `var++` and `var--`).
- `root-job.sh TAR` — the check of the rows: TAR is a complete tree (lmx-dev with libraries, tools, third_party, seed, src). `APPLY=1` lays
  apply_root_exit.py; `APPLY=1 TERN=1` also lays apply_root_ternary.py; `APPLY=1 TERN=1 UPD=1` also lays apply_root_update.py; with APPLY unset it is
  the control. The named cases are every row of scripts.tsv plus the two conditional rows and interpreter_check.
- `scripts.tsv` — one line per script: the expected exit (`exit`; `refused:11` for a refusal by words), the interpreter value (`interp`: `value:N`, or
  `-` for no interpreter row).
- `make_rows.py` — writes the scripts into the tree's tests and their rows into the acceptance table and the interpreter check.
- The root scripts (`r_*`, `root_*`, `form_*`, `call_double`, `probe_decl_double`, `probe_local_cfile`).

## State (28 December, 19:57)

Measured on the complete 227 tree (full-227-v3.tar: lmx-dev, tools, third_party from opus's clean tree; seed and src from 7098bae00). Every run:
GENERATIONS EQUAL, the prepare program built by the given tool.

Candidate `APPLY=1 TERN=1 UPD=1` (the tree of ce392bb1b with apply_root_update.py): **30 of 30 PASS**, the log is root-job-result-upd.txt.
Control `APPLY=1 TERN=1` (the tree of ce392bb1b): 27 of 30; the three reds are `form_incr_pre` (exit 0, 8 expected), `form_decr_pre` (exit 0, 6
expected) and `interpreter_check` (the four increment cases, "another value: 0" each). Log: root-job-result-ce392-control.txt.

| case | expected | control (ce392bb1b) | candidate (+ update) |
| --- | --- | --- | --- |
| form_incr_post (`x++`) | 7 | PASS | PASS |
| form_incr_pre (`++x`) | 8 | exit 0, FAIL | PASS |
| form_decr_post (`x--`) | 7 | PASS | PASS |
| form_decr_pre (`--x`) | 6 | exit 0, FAIL | PASS |
| form_addassign (`x += 1`) | 0 | PASS | PASS |
| form_tern, root_cond_stmt | 2 | PASS | PASS |
| form_tern_fail, form_fail_plain | refused:11 | PASS | PASS |
| interpreter_check | 0 | exit 1, FAIL (4 cases) | PASS |

Hashes of the candidate's kernel files (sha256): walk 00812e45396012f6a69b75fcfa0421dfde0f5e20a0520ce1881fb90bf5192af3; interpreter
b956273a6f6a08c3b68b6a1ad627db0db97e8c6cb06ac1edc3b19b94ea727a38; layout 1c3aeeea6ab35420a317d452b9e6db0476611c532ee8fbe0a8b8259b461a0196 (unchanged).

Earlier state (27 December, 19:00): the ternary share ce392bb1b made form_tern and root_cond_stmt PASS (control 2ba786cfd: exit 0 where 2 is expected).

Not done: the book statements check (books-resume.sh, dev/k3-work/helper/books-227/) is running from row 568 of 710; the first 567 rows are written in
my scratch folder. The earlier stop at row 197 was a fault of the books layout (no kernel folder in the tree I packed), fixed by packing the full tree.
Item 7 (p7e), `(a) := 5` as a statement (opus: for 229) — not verified.
