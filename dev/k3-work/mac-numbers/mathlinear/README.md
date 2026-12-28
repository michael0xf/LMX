# math.linear: norm, slogdet, cond (C99)

    python3 -B mathlinear/apply.py TREE       (after inputtype/, arrayq/, strides/, autoarray/; over 7098bae00)

The package `math` (`math.lm2`, `math.defines`: libm). A program says `packages: math;`.

| Record | State |
| --- | --- |
| `math.linear\norm(A)`, `math.linear\cond(A)` | the books' public record: `T :lmx`, `A :T` |
| `math.linear_at\parts\slogdet(@A)` -> `@math.linear_at\SlogdetParts` (`sign`, `logAbsDet`) | **inner only.** The books write `math.linear\slogdet(A)`; a group writes one result and `norm` gives a `double`, so it needs a verb with a result of its own |
| `math.linear_at\values\norm(@A)`, `cond(@A)` | inner, the working methods |

`norm` is Frobenius (the other orders are not written); `cond` is order 2 by one-sided Jacobi rotations; `slogdet` is LU with the largest pivot. Only `double`. What is no matrix, a number that is not finite where a method factorizes, an empty matrix for `cond`: the failure `interpreter`.

**By a letter:** works where compiled code reaches the package too (see `autoarray/README.md`); a program that reaches it from interpreted code alone is refused by the interpreter at the first C call.

**Over release 228** (`6a9eb0ed1`): `condplace/`, `condinterp/`, `inputtype/` are in it; apply `arrayq/`, `strides/`, `autoarray/`, `mathlinear/` in this order. Proved over 228 on macOS, 28 December: generations 2 = 3; 214 of 214 rows (20 of the four folders). The full table was not run.
