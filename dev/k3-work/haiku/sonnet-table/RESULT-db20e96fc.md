# sonnet's table on db20e96fc (haiku, 24 December 2026)

Tree: the kernel of main at db20e96fc (the same kernel as 1df1a8fcc), with the kernel files and tests of sonnet's folder at db20e96fc overlaid
(kernel/layout.lm2, kernel/walk.lm2; tests/piece_call.lm2, iterate_square.lm2, refused_iterate_line.lm2, refused_iterate_seven.lm2).
Run: run-db20.sh (generations with the shared translator as generation 1; the probes run with product 2).

- Generations: GENERATIONS EQUAL (products 2 and 3). Product 1 differs from product 2 in 2 lines of C, as the change alters what the translator writes.
- First run: 24 of 26 PASS. The four rows refused at 1df1a8fcc (recv_break, recv_continue, recv_return_value, recv_if_else) now PASS.
- recv_assign and recv_group_parens were refused by the rule "a named actual whose name is no input is refused by the name": the body line
  `total := total + 2` after `Recv_..\Looper\run: @total` is one line of the call's block, so it names an input (sonnet's rule, 24 December).
  Rewritten as the same line in square brackets, `[total := total + 2]` and `[total := (total + 2)]`, as sonnet asked; the kernel is unchanged.
- Rerun of the two rewritten probes: 2 of 2 PASS (RESULT-db20e96fc-rerun.tsv).
- Table total on db20e96fc: 26 of 26 PASS.

Files: RESULT-db20e96fc.tsv (first run), RESULT-db20e96fc-rerun.tsv (the two rewritten probes), generations-db20e96fc.log (the generation log).
