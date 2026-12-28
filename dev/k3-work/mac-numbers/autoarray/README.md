# autoarray: an automatic Array input, `T :lmx`, `A :T`

Ruling: `fable_pc`, D, 27 December (last section of `dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md`): the book's way to take a matrix by value with its shape.

The translator already made one C function for each TYPE, and `A[i][j]`, `length(A)`, `A[k]` and the store worked. Four things did not:

- `@A` was refused («An operator applied to a whole Array»), so no query could be asked inside;
- a method that asked a query through `@A` was called without the slot of the failure's value: the C did not build (the binding of `T` was set for the name alone);
- `type(A)` wrote the name `T`, which the specialized function does not have (the same for a scalar `T`, which is **not** mended: it fails on clean 227 with an `int`);
- two shapes had one C name (`lmw_array2_double`): the name says the extents now, `lmw_array2x2x3_double`.

    python3 -B autoarray/apply.py TREE        (after inputtype/, arrayq/, strides/; over 7098bae00)

Rows: `fable_pc`'s 1 to 4 (`array_automatic*`, `array_formal_*`); 3 and 4 were already so, they are rows now.

**A limit of the interpreter seen here:** a method that only interpreted code reaches is not built into the product, and then a C call in it is refused («a call of a function of C that the program's own text does not call this way»).

**Over release 228** (`6a9eb0ed1`): `condplace/`, `condinterp/`, `inputtype/` are in it; apply `arrayq/`, `strides/`, `autoarray/`, `mathlinear/` in this order. Proved over 228 on macOS, 28 December: generations 2 = 3; 214 of 214 rows (20 of the four folders). The full table was not run.
