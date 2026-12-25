# `real`: half a page before the code (mac-numbers, 24 December; base f15eab394)

**Decided (fable_pc, 24 December): (A), the 16-byte cell**, as `decimal`: a system TYPE with a cell the kernel prints itself (alignment 8, opaque), the library handed a place's address. Condition: 113 bits, 15 bits of exponent and 16 bytes are ONE setting of the profile, written as data in one place; the cell's size is read from that row, no constant of it in the walk or the interpreter. The exponent's range is binary128's, so an overflow gives the infinity.

**Signs:** `+ - * /`, unary `- +`, the six comparisons, `op=`, `++ --`, `**`. No `%` (C has none for floating numbers). `**` with an int exponent is the sheet's §4 product; with any other exponent `bf_pow` at the precision.

**Precision:** the profile's one setting, 113 bits, to nearest (`BF_RNDN`), written in one place. No traps: division by zero and overflow give the infinities, an invalid operation NaN, as `double` and `decimal`.

**Conversions** (rows):

| From | To `real` | From `real` to it |
| --- | --- | --- |
| any machine integer | exact (`bf_set_si`, `bf_set_ui`) | toward zero (`bf_rint`, `BF_RNDZ`) |
| `float`, `double` | exact (`bf_set_float64`) | to nearest (`bf_get_float64`) |
| `long double` | exact (two `double`s added where it is wider) | to nearest |
| `bigint` | rounded to 113 bits (`bf_round`) | toward zero, exact |
| `decimal` | to nearest into 113 bits (not exact) | half even into 34 digits (not exact) |

**Common TYPE:** `real` with a machine integer, a machine floating or `bigint` is `real` («наиболее вместительный нецелый»); with `decimal` there is none: the program writes the conversion (the author, 23 December, of `decimal` with `double`; drawn for `real` by fable_pc).

**LibBF:** `bf_add bf_sub bf_mul bf_div`, `bf_neg`, `bf_pow`, `bf_cmp_eq/lt/le` (a NaN is asked first: `bf_cmp` orders NaN as a number, C does not), `bf_atof` for reading, `bf_ftoa` with `BF_FTOA_FORMAT_FREE_MIN` for text. Exact integers of `bigint` use the same wrapper, so no new third-party code. `sqrt exp log sin…` are not part of this step.

**A written numeral.** Its name in the graph is its full spelling (:199), and it stays so: nothing is rounded till a `real` receives it. A `real` place holds the value made from that spelling once, correctly rounded. **The one hard part:** the kernel must make those 16 bytes itself (a DATA field, a program without the library's door at build), and print them back as text. That is exact arithmetic on limbs (the number as `n / 10^k`, one division, round half even), which the kernel has for `bigint` only in part; the other way (shortest digits that read back) is the harder half. **First step by the page, as with `decimal`:** probes before kernel code — LibBF under TinyCC making and reading binary128 against Python (`fractions`), on the Mac, then haiku on Linux and Windows.

**Probe (run on the Mac, TinyCC and clang): `probe128.c` and `probe128.py`.** 3163 numerals against exact fractions: signed zeros, the smallest subnormal and halves of it, the least normal, the largest finite and past it, exact ties of both parities and a hair to each side, 3000 random. Reading, the text LibBF writes (`BF_FTOA_FORMAT_FREE_MIN`), and reading that text back: none wrong. **One fault found:** `bf_atof` with `BF_FLAG_SUBNORMAL` rounds an exact half of a subnormal up, not to even (`bf_round` alone is right). The way round, in the probe: read to 130 bits toward zero over the whole exponent range, add a sticky bit where that lost anything, round once into the format. Linux (the pinned TinyCC, WSL) and Windows (TinyCC win32) by haiku at 9e4bc435e: the same line, none wrong, `long` of 32 bits among them.

## Slice 1, the TYPE (24 December, over join 203)

**The bytes are the library's** (fable_pc, «(L)»): the kernel makes no byte of a `real`. One reading method and the text back are in `third_party/…/libbf/lmx_real.c`, the module `Real` (`libraries/numbers/real.lm2`); LibBF stands once in a translation unit through `lmx_libbf.c`, which `lmx_bigint.c` takes too. The profile 113/15 is in `lmx_real.c`; the cell's 16 bytes are the TYPE's row in `types.lm2`.

**In the slice:** a local place, a copy, an assignment of a written number, an input, a result, an element of an Array, the refusals of a suffix and of a program without the package. **Not in it:** a DATA field with a written number (the frame's road, coder and fifth); a letter (the receiving Thread is interpreted: slice 5, `decimal` stops there too).

**What the word costs:** `real` is a TYPE word now, so no method and no local read at the head of a statement may bear it (renamed: `double_type`, `floating`); in the C an identifier `real` is written `lmw_real`; `(tons :real)` reads as `real: tons`, as `(moisture :decimal)` does (three records of parser-set-reference.txt).
