# The book programs on kernel 221, macOS (mac, 26 December 2026)

[`../CHECKS-221.tsv`](../CHECKS-221.tsv): the 764 programs of [the books](../../astra-web/books/README.md) at 49467f6c60, each translated, built with TinyCC and
run, and each asked of the interpreter by a letter, by the tool built from 18faae8e54. Totals: так 446, не написано 263, иначе 45, `?` 8, непроверяемо 2.

* `before_on`, `verdict_before`: the verdict of CHECKS-219.tsv, else of STATEMENTS.tsv / OPERATORS-218.tsv (Linux). A program whose two answers did not change
  keeps it; a changed one is read against `expected`; `?` is a refusal whose words changed, to be read by hand. g0596/01b expects 3, g0690/01a expects 2.
* Right before and not now, four: s0273/01a, s0273/01b (a quoted name that is no C identifier), s1913/01b (`length` of an `lmx` pointer), s2046/02b (the shape
  of an Array is now refused by the translator, not at run). All four answer the same by the tool of 220 and as before by the tool of 219, on this Mac: not of 221.

```sh
sh dev/k3-work/mac/books221/run.sh <tool>/lmx answers.tsv
```

```sh
sh dev/k3-work/mac/books221/run.sh <tool>/lmx operators.tsv --operators
```

```sh
python3 -I dev/k3-work/mac/books221/judge.py CHECKS-221.tsv answers.tsv operators.tsv
```
