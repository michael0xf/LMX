# fold (helper, 22 December 2026): hand tests and probes, WORK IN PROGRESS, NOT in kernel-3.

The generator and its output are in kernel-3/tests/ (fold_random_gen.lm2, fold_random.lm2), with two rows in tools/lmx_dev/acceptance_cases.tsv.

- fold_random_hand10.lm2, fold_random_nine.lm2, fold_random_negative_control.lm2: the first hand version (ten pairs; pair 2 refused by the translator's gap with the conditional over locals; nine pairs pass) and its negative control.
- probe/: one-line probes of the conditional (fold_probe_1, 5, 11, 12).
