# LMX link and argument revision — pending acceptance cases

These sources encode the link/argument rules, reviewed against the 2 December revision and the 3 December clarification on graph construction. They are acceptance expectations,
not execution receipts. Run each source in a fresh independent fixture. The
archive includes an outdated `selfbuild` implementation for reference; it does
not establish a current compiler/interpreter for these acceptance cases.

The ten cases cover static and computed nonoperator `lmx` expansion, a computed
operator link, explicit whole-pointer passing, repeated fields in an unused Structure,
indexed same-named structures, repeated execution of one declaration, signature
extraction without initializer execution, a single grouped right argument and
an unselected producer with no effects.

The expectation file retains `NOT_RUN` for both interpreter and native paths.
A producer's declared `lmx` result is expanded only after that producer is
actually demanded; already completed effects must not be repeated.

A blank physical line closes a method body before the next root declaration. The source files include those boundaries so that each input can be checked directly. [Source levels and separators](../../docs/short/GRAMMAR.md#3-разделители-и-уровни)

Case 005 contains only `Owner` with `int: x 1` and `int: x 2`. The graph must build and retain both fields. `Owner\[0]x` reads 1 and `Owner\[1]x` reads 2. No call in this source uses `Owner` as DATA. For the corresponding compile-time error, see the example in which `Run` has a parent containing two separate declarations of `v`. [Graph occurrences and call validation](../../docs/spec/LMX_semantics_guide.en.md#graph-field-occurrences)
