# `real`: half a page before the code (mac-numbers, 24 December; base f15eab394; nothing run)

**Signs:** `+ - * /`, unary `- +`, the six comparisons, `op=`, `++ --`, `**`. No `%` (C has none for floating numbers). `**` with an int exponent is the sheet's §4 product; with any other exponent `bf_pow` at the precision.

**Precision:** the profile's one setting, 113 bits, to nearest (`BF_RNDN`), written in one place. No traps: division by zero and overflow give the infinities, an invalid operation NaN, as `double` and `decimal`.

**Conversions** (rows):

| From | To `real` | From `real` to it |
| --- | --- | --- |
| any machine integer | exact (`bf_set_si`, `bf_set_ui`) | toward zero (`bf_rint`, `BF_RNDZ`) |
| `float`, `double` | exact (`bf_set_float64`) | to nearest (`bf_get_float64`) |
| `long double` | exact (two `double`s added where it is wider) | to nearest |
| `bigint` | rounded to 113 bits (`bf_round`) | toward zero, exact |
| `decimal` | **no row** until the author says, as `decimal` with `double` | no row |

**Common TYPE:** `real` with a machine integer, a machine floating or `bigint` is `real` («наиболее вместительный нецелый»); with `decimal` there is none.

**LibBF:** `bf_add bf_sub bf_mul bf_div`, `bf_neg`, `bf_pow`, `bf_cmp_eq/lt/le` (a NaN is asked first: `bf_cmp` orders NaN as a number, C does not), `bf_atof` for reading, `bf_ftoa` with `BF_FTOA_FORMAT_FREE_MIN` for text. Exact integers of `bigint` use the same wrapper, so no new third-party code. `sqrt exp log sin…` are not part of this step.

**The value — yours to choose.**
- **(A, mine) a fixed cell of 16 bytes, IEEE binary128:** its mantissa is 113 bits, exactly the profile's precision (LibBF makes it with `bf_set_exp_bits(15)` and `BF_FLAG_SUBNORMAL`). A primitive as `decimal` is: copied, passed, returned and posted by value, no Array, nothing for the collector; the walk and the interpreter take it by the road of `decimal`.
- **(B, the sheet's §1) an Array** of words as `bigint` (sign, exponent, mantissa): serves a context that states another precision. No context exists in the language yet.

**A written numeral.** Its name in the graph is its full spelling (:199), and it stays so: nothing is rounded till a `real` receives it. A `real` place holds the value made from that spelling once, correctly rounded. **The one hard part:** the kernel must make those 16 bytes itself (a DATA field, a program without the library's door at build), and print them back as text. That is exact arithmetic on limbs (the number as `n / 10^k`, one division, round half even), which the kernel has for `bigint` only in part; the other way (shortest digits that read back) is the harder half. **First step by the page, as with `decimal`:** probes before kernel code — LibBF under TinyCC making and reading binary128 against Python (`fractions`), on the Mac, then haiku on Linux and Windows.
