# `merge` keeps a branch that is `independent` and `immutable`, for 230

`python3 -I apply.py KERNELFOLDER` (layout.lm2, graph_transfer.lm2, arrays.lm2, interpreter.lm2), over 96304a03b.

Rule: LMX_semantics 14.3.3. A branch under both words is not copied: the result of `merge` refers to the original. A branch under `immutable` alone is copied as before. «A failed qualification is rejected, not hidden by copying»: before the branch is kept, every reference stored in its tree is asked (9.3.2). It must lead into the branch, to what is immutable already, or to a method; else the merge is refused by words, in the compiled program by a stop.

A reference that is still written as `@Name` or `@(A\B)` is looked for by its name, past the `independent` too: there it is written, whether it may be read or not. A reference to a place of a primitive is let through.

Proof (k241: all seven parts of 230 over the released 229, 96304a03b): generations 2 and 3 equal, C 636392e6f379b199, 48 graph prototypes, strict pointers clean; all rows of the seven parts right, 57 of 57. Nine rows in ACCEPTANCE-ROWS.tsv, by both roads. Three rows of the table change from `abort` to 1: ACCEPTANCE-CHANGED.tsv.

An earlier text of this page said that such a reference is refused when the branch is built. It is not: the building of `immutable:` does not check it yet (a part of 231).
