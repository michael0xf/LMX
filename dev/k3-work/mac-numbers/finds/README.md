# finds: the two smallest programs for coder (28 December)

Both fail on the released 228 (`6a9eb0ed1`, `build/mac/tool228`).

- `path-result/probepk/probepk.lm2`, a package, with `path-result/trivial.lm2`, a program that says `packages: probepk;` in its row and reaches nothing of it: the tool refuses
  the program, «the native rows and thunks that the translator wrote are refused by its own reader» (exit 11). The package has a field holding a method whose result is
  written by a path (`@at\Parts`), and the method it calls returns a `cast:` to `@Parts`. With the method returning `at\Parts` instead of the cast, it passes.
- `scalar-type/type_of_T.lm2`: `T :lmx`, `A :T` with an `int`, and `type(A) = type(A)` inside: the C does not build, «use of undeclared identifier 'T'». `type(x)` used as a
  TYPE of a declaration (`y :type(x) x`) is another reader and answers right.
