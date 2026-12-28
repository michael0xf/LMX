# `merge` keeps a branch that is `independent` and `immutable`, for 230

`python3 -I apply.py KERNELFOLDER` (graph_transfer.lm2, arrays.lm2, interpreter.lm2), over the stack of 229.

Rule: LMX_semantics :2606. A branch under both words is not copied: the result of `merge` refers to the original. A branch under `immutable` alone is copied as before. What such a branch refers to is checked when it is built (9.3.2), so `merge` does not ask it again.

Six programs, the same answers by the translator and the interpreter: ACCEPTANCE-ROWS.tsv. Three rows of the table change from `abort` to 1: ACCEPTANCE-CHANGED.tsv.
