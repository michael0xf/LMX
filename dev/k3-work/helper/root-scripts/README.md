# The exit value of the root (helper, 27 December 2026; item 1 for 228)

The rule (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): the exit value of the root is the value of its last statement that is an expression
whose value nobody took. An assignment, a declaration, a condition (`if:`), a loop or a transfer supplies none; a value with no route to int gives 0.

## What is here

- `apply_root_exit.py TREE` — lays the candidate onto the kernel files of TREE (lmx-dev/kernel-3/kernel: interpreter.lm2, layout.lm2, walk.lm2 of the
  227 release) by three steps, each looking for its anchors exactly once (a step that does not find them stops the run, and nothing is written):
  `p1d_patch.py` (the mark of the root's own statement, and its field in layout.lm2), `p1g_interp.py` (the parenthesized call, the clear that keeps the
  value of an expression, the answer of an expression that is no call), `p1h_walk.py` (the translator's `return:` for the root's last expression, and the
  route into int asked as a declaration asks it).
- `root-job.sh TAR` — the check of the rows: TAR is a complete tree (lmx-dev with libraries, tools, third_party, seed, src); with `APPLY=1` the candidate is
  applied by apply_root_exit.py; with APPLY unset it is the control (the kernel of the tar as it is).
- `scripts.tsv` — one line per script: the expected exit (`exit`), the interpreter value (`interp`: `value:N`, or `-` for no interpreter row).
- `make_rows.py` — writes the scripts into the tree's tests and their rows into the acceptance table and the interpreter check.
- The root scripts (`r_*`, `root_*`, `form_*`, `call_double`, `probe_decl_double`, `probe_local_cfile`).

## State (27 December, evening)

Compiled road (the translator, walk p1h4; before the identity of the TYPE was added, the same results):
- `2 + 3` (5), `x` (7), `(Two\run())` (2), `call_double` (0), a declaration (0), a loop (0): PASS.
- **The ternary `Sum\run(100) = 5050 ? Two\run() : Three\run()` (form_tern, root_cond_stmt): exit 0, 2 expected.** Still open. The translator writes the
  conditional as a C statement without `return` (`chosen` is called from the form `framed` of state_slot_text_to_int, walk.lm2 around 31052 of the joined
  copy) — the root's last expression does not reach the writer with the flag. A separate small share, when the rest is green (opus).
- `2.5` and `"abc"` as a bare line of the root: refused in words, as the table of the refusal says (refused:11) — by opus's decision (no TYPE by the look
  of a literal). `probe_decl_double` (`n :int d` with `d :double 2.5`): refused by the table (no route from double to int).

Interpreter road (interpreter p1g on the root candidate): not verified on the 227 release yet; the check of today ran on a tree of mine that mixed the
release with files of an older joint tree, and that tree does not take the 227 kernel (product 2 exit 70). The control of the clean release runs now.

Open: the expression forms of `x++`, `++x` (the value: prior, new) and `+=` (no value) — not written; the length of a Structure through a path with a
comment (item 7, p7e) — not verified.
