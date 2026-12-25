# `((cast: (@T) p))\field`: brackets within brackets before a path (mac, 25 December 2026, over 217; asked by opus: the sljit refusal)

`kernel-3/kernel/interpreter.lm2` is a whole file over `BASE`. Test `kernel-3/tests/interpreter_twice_bracketed.lm2`, row in `ACCEPTANCE-ROWS.tsv`.

The second count of `sljit_int` and `sljit_wide` stopped at «a path whose Structure is not found is not interpreted yet». The path is `((cast: (@KernelTypeFields) form\storage))\family` (tests/sljit_emit.lm2): the interpreter took off one pair of brackets only. Inner pairs are now taken off too.

PROOF (macOS): the test gives 101 without the mend and passes with it; generations equal; the C and text of main by the two tools the same; 149 neighbouring cases asked, 149 passed; own_judge: own not PASS 0.

NOT closed: the next causes of the second count — `sljit_int` now runs past its 60 s (the alarm of run_row.sh), `sljit_wide` stops at «an index of what is no Array of a system TYPE or of pointers is not interpreted yet».
