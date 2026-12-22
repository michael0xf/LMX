# fold (helper, 22 December 2026): work in progress, NOT in kernel-3.

- fold_random_gen.lm2: the generator of the test. It prints the program as text (seed 88172645463325252; 60 valid pairs, four forms each: LB, LU, EU, EB; 8 undefined sources). The switch of the family ?: over locals is CONDITIONAL_LOCALS (0 here; sonnet's hash switches it on).
- fold_random.lm2: the output of the generator with CONDITIONAL_LOCALS = 0, the text that is translated. Run through the shared tool: 60 valid pairs agree in the four forms; 4 of the 8 undefined sources are folded into a value (a finding): 7 << 40 gives 7696581394432, 2147483647 + 1 gives 2147483648, 7 << 31 gives 15032385536, (2147483647 + 1) * 2 gives 4294967296. Exit 1 with those four lines.
- With CONDITIONAL_LOCALS = 1 the translator refuses at the first conditional over locals: "a form is not written yet: conditional q1" (exit 15), the gap that goes to sonnet.
- Negative control (one literal changed in pair 1): exit 1, the pair printed with its sources, both values (-7 and -6), widths and signs.
- fold_random_hand10.lm2, fold_random_nine.lm2, fold_random_negative_control.lm2, probe/: the first hand version (ten pairs; pair 2 refused by the gap above; nine pairs pass), and the one-line probes of the conditional.
