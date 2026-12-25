# The TYPE of an operation by its sign, told without computing it (25 December 2026, over 208, 167b64bda, with the parts of 209)

Found by opus: sljit_int ended with 110 in the table of 209. Its «interpreter» had been machine code until ../handed; interpreted, `a < b ? ((+a & 037) << 2) | (b & 0x3) : (~a ^ b) >> 2` was refused, «a conditional whose other branch has no TYPE that is told without evaluating it»: the TYPE was told of + - * / and of comparisons, and not of % & | ^ << >>.

`apply.py KERNELFOLDER`, by words, after ../element-type:
- static.lm2: the rule of the TYPE of an operation stood inside the count of constants; it is a method of its own now, `Static\arena_code_left_right_to_ref_lmx\made`, and the count of constants asks it;
- interpreter.lm2: the telling asks the same method for every sign of two sides. `**` is not told: its TYPE depends on more than its sides.

Test interpreter_sign_type: ten expressions whose TYPE shows in the answer (-1 beside a branch of uint is 4294967295), and the expression of sljit_int. The compiled program gives the same eleven.

sljit_int: 110 before, 0 after, on macOS. sljit_wide: 0. No other refusal stood behind the first.

WHAT COUNT.md OF ../handed HAD NOT SEEN: these two rows were «not built» in it, for want of sljitLir.c, and I did not follow them up.

PROOF (RP14, macOS, 25 December, over 167b64bda by the short way, with called-reads, not-ready, top-rows, handed, element-type, mac-sonnet's lists-groups laid in this order, then this): generations equal, C 86b19f6a70b12c4d; the C of main by the two tools the same byte for byte; 97 cases asked, 97 passed. sljit_int and sljit_wide are not among them: they were run apart, by the long way, with their package.
