# The rows beyond 64 bits: which libraries, and the conversion rules of decimal and real (17 December 2026, sonnet)

A note before any code, step 3 of Opus's order after NUMBER-TABLE-1217. The table is in the kernel (`Numbers`, ceb61f41c); the rows N1 to N3 above 2^64 − 1 (`bigint`), N4 and N5 beyond a 64-bit coefficient (`decimal`), `1 / 3.0` and `1e5000` (`real`), and N6 beyond an `ldouble` (`real`) are not written. This note says what the language already has for them, what the kernel can carry, and what the conversion rules are.

## 1. What the language has

The numeric types are the language's, through libraries behind adapters (`html/operators/`, `docs/core_catalog/bindings/number.lm2`, 18 604 lines of adapters):

| type | libraries (operator pages) | what they hold |
| --- | --- | --- |
| `bigint` | LibTomMath, imath | arbitrary-precision signed integers; imath also rationals (a numerator and a nonzero denominator) |
| `decimal` | decNumber, mpdecimal | decimal numbers with a context (precision, exponent limits, rounding, traps) |
| `real` | libbf, LibTomFloat | binary arbitrary-precision floating numbers with a context |

(semantics #mathematics: «a backend library is an implementation choice, while the source contract defines range, precision, rounding, and conversion behavior».) The kernel has none of them: its own sources are L2 over C99 only (`<float.h> <stdio.h> <stdlib.h> …`), the self-build of the kernel includes no third-party C library, and `Static` and `Fold` hold sign and a 64-bit magnitude, or sign, a 64-bit coefficient and a decimal exponent, by hand.

## 2. What the kernel can carry

A fold beyond 64 bits needs exact arithmetic inside the kernel, before any program has included a library. Two ways:

- **A. the kernel carries a small exact arithmetic of its own**, in L2: a `bigint` as an array of 32-bit limbs (add, subtract, multiply, compare, divide with remainder, conversion to and from decimal text and to an `ulonglong` by the low bits), and, over it, a **rational** (numerator and denominator, reduced by the gcd). Everything the grouper computes of bare numbers is then exact: integers beyond 64 bits are `bigint`; a decimal fraction is a rational with a power of ten; `+ - * /` of bare numbers never leaves the rationals, so `1 / 3.0` is `1/3` held exactly, with no context and no precision to choose; the machine-size cases (the published folds) are the same values in the same representation. About 500 lines of L2 with its own tests, no new dependency, and the kernel stays self-contained for the self-build.
- **B. the kernel calls the libraries of the language** (LibTomMath for `bigint`, mpdecimal for `decimal`, libbf for `real`): they must be compiled into the kernel's own build, the seed and the three generations carry their C sources, and each needs its context (precision, rounding) chosen for a fold, which the semantics leaves to the program.

I propose A for what the grouper computes of bare numbers, and the libraries for what the PROGRAM computes with `bigint`, `decimal` and `real` values at run time: the fold has no context, so it must be exact or not at all, and the rationals are exactly that. `real` (binary, with a context) enters the table where the value is irrational or beyond the range of the exact representation we keep: `1e5000` is a rational too (a power of ten), so with A the row N5 never needs `real`; N6 beyond an `ldouble` is a dyadic rational, also exact. `real` stays the assigned type of what a context decides (`sqrt`, `sin` of a bare number), which the grouper does not fold.

## 3. The conversion rules

The grouper computes by «the standard conversion rules of the corresponding primitive types», and the translator converts the assigned type to the required one once:

| from | to | rule |
| --- | --- | --- |
| a bare integer or rational (exact) | a machine integer type | an integer that fits: itself; one beyond the type: its low bits (the published rule); a fraction cannot be held: the conversion is the usual one of the primitive types, `double` first (Q4: an integer variable with a bare fraction) |
| a bare rational | `float`, `double`, `ldouble` | ONE rounding of the exact value to the precision of the place (round to nearest, ties to even): `digits_to_int` does it from the decimal digits; for a non-terminating rational the quotient of the two integers is rounded once, not the quotient of two roundings |
| `bigint` beyond 64 bits | a machine integer type | the low bits, as an `ulonglong` is taken by a narrower type |
| `decimal` or `real` (a value of a program) beside a machine operand | the machine type's | the usual conversion of the library: explicit, the program chooses (no automatic narrowing from `decimal` or `real` to a machine type); a bare number beside a `decimal` or a `real` takes THEIR type, exactly |

The last row is the author's rule read in the other direction: «an automatically assigned type is automatically converted to the type really required», and a bare number beside a `decimal` is required as `decimal`.

## 4. Order of work

1. The exact arithmetic in L2 (`Exact`: `bigint` limbs, rational), with unit tests of its own (`physical`-style) and the model in Python for the expectations; nothing calls it yet.
2. The rows: `Numbers` gets the assigned type of the rows beyond 64 bits; `Fold` holds a value as a rational beyond 64 bits instead of leaving the operation as written; the references get the cases that stay as written today (`1 / 3.0`, `12345678901234567890.5 + 1`, `18446744073709551615.0 + 18446744073709551615.0`, `1e5000 * 1`).
3. The conversion at the place (`digits_to_int` becomes the conversion of a rational, one rounding), the text (the Printer writes the name; for a rational with no finite decimal, `1/3`, a name is needed: a quotient written `(1 / 3)` is the one honest text, or the place's rounded digits), grammar 1.3 («outside the range of every numeric type») corrected.

## 5. Questions for Opus

R1. A (the kernel's own exact integers and rationals) for the fold, the libraries for the program's `bigint`, `decimal`, `real`? The alternative B puts three C libraries into the self-build.
R2. Is the exact type of a quotient that is no finite decimal a rational (`1 / 3.0` is `1/3`)? It is the only exact answer without a context, and imath already holds rationals; a `decimal` with a precision, or a `real`, would need a context that a bare number does not carry.
R3. The text and the name of such a value (§4.3): the name of a rational with no finite decimal has no decimal spelling. I propose that the fold leaves a quotient that is not a finite decimal as the operation `(1 / 3.0)` in the graph (a name by its operands, no folded record) but computes with it exactly inside a group (`1 / 3.0 * 3` is `1`), as the fold of the reader already does for what it can name.
R4. A bound for the fold's size (a number of limbs, such as 4096 bits): `1e100000 * 1e100000` is a number the grouper can compute but nobody should spell. Beyond the bound the operation stays, as an error of the program says it, not of the kernel.
