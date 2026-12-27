# Operator over a variable of TYPE lmx (examples' request, section 67 of WALK-NOTES-20261222)

Fifteen programs with `Probe` (run, `return: int`), with `programs/`, `twins/` (the program without its `end:` line) and `EXPECTED.tsv`.
Written by `make_lmx_operator.py`; not run yet.

- `lmx_*`: `x :lmx @Lo228S` with `x * 2`, `x = 5`, `x < 7`, `x && 1`, `-x`. `x++` is not written, as asked.
- `bare_*`: the same operators on the bare Structure: the answers must match the `lmx_*` ones.
- `box_*`: declarations only (`Lo228Box`): `Lo228Box + 1` and `x + 1` with `x :lmx @Lo228Box`: refusal expected for both.
- `refuse_*`: the translator's refusals as asked: a reassigned variable (`x := @Lo228T`), an address taken (`p :@@ @x`), an input of
  TYPE lmx (`Lo228F\f(@Lo228S)`).

Names: the examples' `S`, `T`, `Box` and `f` are `Lo228S`, `Lo228T`, `Lo228Box` and `Lo228F`: the case preparation takes in test files
that declare the same root names (the owed run showed it for `S` and `Box`), and no test file of the copy declares these four.

Expected values come from the book: an operator follows its template and an operand is grouped as its contents (11.1, line 1956;
6.2.1, line 667), so `S` is 5 as an operand; `-5` as an exit code is read mod 256 by the team's rule. The refusals keep the expected
answer of the program, so a refusal on the translator is a word answer, not a wrong one.
