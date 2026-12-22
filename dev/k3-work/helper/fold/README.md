# fold (helper, 22 December 2026): work in progress, NOT in kernel-3.
# fold_random_hand10.lm2: the ten pairs by hand; pair 2 (the conditional with locals) is refused by the translator: "a form is not written yet: conditional".
# fold_random_nine.lm2: the nine pairs without pair 2: PASS on main 85c74607d.
# fold_random_negative_control.lm2: pair 3 with one literal changed: FAIL exit 1, prints the pair with both values.
# probe/: one-line probes of the conditional (fold_probe_11: locals, refused; fold_probe_12: literals, PASS; fold_probe_1 and 5: comparisons, PASS).
