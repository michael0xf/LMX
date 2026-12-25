# deferred: a declaration handed to a call (LMX_semantics 7.7; examples, 25 December 2026; over kernel 218, 05ae3c39d2)

Forms 1 and 2 of the review of 7.7. Form 2 (the receiver runs a held declaration `b()`, each time with its initializer and its place) was written already. Form 1: a declaration handed to an input written `@:` that the method never names is not run and not read, so nothing is written for it; before, the translator refused it (15).

- `apply.py KERNELFOLDER`: `walk.lm2`. A declaration is a declaration cell or a record under a name that does not spell its value (`other :int 0`).
- `lmx-dev/kernel-3/tests/`, `ACCEPTANCE-ROWS.tsv`: astra's `s1242/02a`, `03a`, `03b` with their answers 1, 0, 1, and the interpreter case with the same texts.
- `DESIGN.md`: form 3, with fable_pc's ruling.

Checked on macOS: the C of the unpatched kernel differs only by the mark, generations 2 and 3 equal, the four rows and 63 neighbours pass. Linux not run.

Not written: the labelled form `Store\take(b := b :int Source\next(), …)` (`s1242/02b`). The reader takes `b := b` as one Frame and leaves `:`, `int` and the call as separate cells of the argument list, so neither road sees a declaration under a label. That is the reader's work.
