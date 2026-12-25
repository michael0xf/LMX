# sys-name: `sys.name(identifier)` gives the bytes of a written identifier (examples, 25 December 2026; over 9685b27632)

LMX_semantics 13.8 (:2380), the book statement s2370_5: the argument is a written identifier; it may be undeclared, reads no variable and calls nothing. Before: the translator refused it («the name is not declared», «a name that is not declared here»), the interpreter refused the call.

- `apply.py KERNELFOLDER`: `walk.lm2` (its TYPE is an Array of char; its text the string of those bytes; a `[]char` declared from it takes it as a written text) and `interpreter.lm2`.
- `lmx-dev/kernel-3/tests/`, `ACCEPTANCE-ROWS.tsv`: `cat` gives 3 bytes, `кот` 6, a declared `count` its own 5; the interpreter case asks these and the one-actual form `First\byte(sys.name(cat))`.

Checked on macOS: generations 2 and 3 equal, the four rows and 47 neighbours pass. Linux not run.

The translator has no row for the one-actual form: a call through a path that takes an Array argument is not written there with a plain `"cat"` either (refused 15, «a call of a method reached through a path»).
