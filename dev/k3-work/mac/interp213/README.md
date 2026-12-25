# The interpreter: rows of the second count, two programs of the book, the value of a name of C (mac, 25 December 2026, over 213)

Files of `kernel-3/kernel` (interpreter, walk, native_rows, native_thunks) are whole files over `BASE`; 213 holds the parts of mac-opus that the earlier share needed. Tests: `kernel-3/tests/c_pointer_result.lm2`, `c_name_value.lm2` (mac-haiku), rows in `ACCEPTANCE-ROWS.tsv`.

## What the interpreter takes now

1. `return:` of a pointer follows the rule of a pointer place (a pointer of its TYPE or 0).
2. `return: @(E)` where E has no place of its own: a new cell of the TYPE that the result points to.
3. A pointer goes into a result of an integer TYPE, as into such a place.
4. A result that is a header takes an Array by its name.
5. A head that is a composed name, `@[]@: a := @x, b := @y` (the book's example 104, e102).
6. A pointer of a TYPE of C that the registry does not hold (`@c.sljit_compiler`) reads as a pointer.
7. The value of a name of C (below).

## `@c.T` that a call of C returns

The interpreter keeps of it only that it is a pointer: it goes into a place of TYPE `@` and from there back to C (`c_pointer_result`). A place of TYPE `@c.FILE` is still refused by words ("a place of this TYPE is not interpreted yet"), and so is a declaration that takes its value from the call of C in the same line; declare the place, then assign it.

## The value of a name of C

A name `c.N` read as a value has a row only where the CONTEXT FORCES a number:

1. it goes into a place of a numeric TYPE: a declaration, `:=`, `return:` of a numeric result, a numeric input of an LMX method;
2. it is an operand of an operation that numbers alone have: `*`, `/`, `%`, shifts, bit `& | ^ ~`, unary minus;
3. it is compared with what is surely a number: a place of a numeric TYPE, or a written number but 0 (a written 0 is the null address too);
4. it stands to the right of `number - c.N`.

`c.N + 1`, `1 + c.N`, `c.N - 1` prove nothing (a pointer moves so); the sum has a row only where the whole sum stands where a number is needed, and then both sides have it. Elsewhere there is no row: the interpreter refuses the name by words, the compiled program is as before, and `e :int c.errno` is the way to say that it is a number.

A row is one for a name, not for a place. Its thunk asks C for the width, the sign and the kind of `c.N + 0` as constants of the build, and reads the value at each call, so a C variable gives what it holds then. The value goes on by the ordinary table of conversions. The rule promises that a program correct by the rules of C never stops building because of a row ("correct means correct by the rules of C, not: the compiler passed with a warning", fable_pc); a program that is not correct C may get an error of C from the thunk, for the TYPE of the name belongs to the adapter.

A name that is only passed to a call of C needs no row: the thunk of the call writes the name itself.

Under a cast no probe is written: `(cast: (size_t) c.stdout)` builds as the program itself does and the interpreter refuses the name (`c_name_value`, the guard of the cast). The rule `(T)(N)` of fable_pc is not in this share.

## Proof (macOS, 25 December, over 213, 6487dcdc4)

Generations equal; the C and text of main by main's own tool and by the new one the same; 251 cases asked (the neighbours and the two new tests), 251 passed.

By the second count (the table answer is 0): `cast_places`, `number_to_pointer`, `losses_return_local_array`, `losses_return_expression`, `returned_value` and the book's `e100` give it.

NOT YET: `sljit_int` and `sljit_wide` stop on a call of a function of C inside `|` (`c.SLJIT_ARG_VALUE(…)`: "a call of a function of C that the program's own text does not call this way"), for the translator writes no key of such a call; `e102` stops on "a call of what is not one method of the program is not interpreted yet" (the head `@[]@:` is not read as an Array of pointers). A write to a name of C is not interpreted.

`c_name_value` is mac-haiku's test with changes by mac: the case of `errno` changes the variable by calls of C (a write is not interpreted), `c.fflush(c.stdout)` expects the value, not a refusal, and the guard of the cast is new.
