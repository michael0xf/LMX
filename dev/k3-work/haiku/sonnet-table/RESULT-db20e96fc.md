# sonnet's table on db20e96fc (haiku, 24 December 2026)

Tree: the kernel of main at db20e96fc (the same kernel as 1df1a8fcc), with the kernel files and tests of sonnet's folder at db20e96fc overlaid
(kernel/layout.lm2, kernel/walk.lm2; tests/piece_call.lm2, iterate_square.lm2, refused_iterate_line.lm2, refused_iterate_seven.lm2).
Run: run-db20.sh (generations with the shared translator as generation 1; the probes run with product 2).

- Generations: GENERATIONS EQUAL (products 2 and 3). Product 1 differs from product 2 in 2 lines of C, as the change alters what the translator writes.
- Probes: 24 of 26 PASS. The four rows refused at 1df1a8fcc (recv_break, recv_continue, recv_return_value, recv_if_else) now PASS.
- Refused by the tool (exit 11), "the call names an input the method does not have total":
  - recv_assign and recv_group_parens: the body line `total := total + 2` (in recv_group_parens `total := (total + 2)`) follows `Recv_..\Looper\run: @total`. The rule "a named actual whose name is no input is refused by the name" reads that body line as a named actual of run, which has no input total. Both passed before db20e96fc (22 of 26 at 1df1a8fcc).

Files: RESULT-db20e96fc.tsv (the driver's lines), generations-db20e96fc.log (the generation log).
