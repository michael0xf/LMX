# `lm_g<N>` named twice in one method (mac, 28 December; for 231)

`python3 -I apply.py KERNELFOLDER` (walk.lm2 only), over 230 (be5e0b91d). docs/spec/examples/array_expressions/place_rotation did not compile (TinyCC: redeclaration of `lm_g1`):
the temporaries of a group assignment and the Structure of `return: (x y …)` took their numbers from two counters and wrote one name. Now one counter.
One row (`rows.tsv`, exit 21). Proof: generations equal; the row and 60 neighbours 61 of 61; place_rotation compiles and exits 0.

черновик: нет, искал в dev/k3-work/finder/ASTRA-DRAFTS-PART2-20261228.tsv (examples, not a draft of the translator); this is a fault of the translator, not a new form.
