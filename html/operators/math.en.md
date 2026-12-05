# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math`.

Scalar functions take numbers; sequence operations combine several values into a result. Matrix and element-wise language forms appear in the final section; named matrix methods are covered under linear algebra.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L17) | Elementary and special mathematical functions, including probability distributions. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L46853) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1099) | Strings, memory and portable standard-library operations. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L44675) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [A `sqrt` wrapper: argument validation and handling `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm2#L6)

### Argument validation in a wrapper

The wrapper validates its argument before the native call. The `return` declaration sits beside parameter `value`, and the caller handles `NumericDomain`. `SqrtExampleClient\run()` returns `3.0`.

```lmx
L2:
    include: "<math.h>"

mathExample:
    sqrtContext:
        double: value
        return: double
        sqrt:
            throws: NumericDomain
            if: value < 0
                throw: NumericDomain()
            L2:
                return: c.sqrt(value)
    ---
    @: sqrt @sqrtContext\sqrt

SqrtExampleClient:
    return: double
    run:
        return: mathExample\sqrt(9.0)
        catch:
            NumericDomain:
                return: -1.0
```

## Related groups

- [Filters](math-filter.en.md) — `math\filter`.
- [Curve fitting](math-fit.en.md) — `math\fit`.
- [Numerical integration](math-integrate.en.md) — `math\integrate`.
- [Linear algebra](math-linear.en.md) — `math\linear`.
- [Differential equations](math-ode.en.md) — `math\ode`.
- [Optimization](math-optimize.en.md) — `math\optimize`.
- [Splines](math-spline.en.md) — `math\spline`.
- [Signal transforms](math-transform.en.md) — `math\transform`.

## Standard methods

| Method | Form | Action |
| --- | --- | --- |
| [`math\argMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L90) | `argMax(items)` | Return the zero-based index of the first maximum value. |
| [`math\argMin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L82) | `argMin(items)` | Return the zero-based index of the first minimum value. |
| [`math\clamp`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L141) | `clamp(value, lower, upper)` | Clamp a value to an inclusive interval; reversed bounds raise NumericDomain. |
| [`math\divMod`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L187) | `divMod(dividend, divisor)` | Return an exact floor quotient and a remainder with the divisor's sign. |
| [`math\extrema`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L98) | `extrema(items)` | Return a pair of the original minimum and maximum values. |
| [`math\gcd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L159) | `gcd(first, second)` | Compute the exact nonnegative greatest common divisor; two zero inputs produce 0. |
| [`math\lcm`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L174) | `lcm(first, second)` | Compute the exact nonnegative least common multiple; a zero input produces 0. |
| [`math\max`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L124) | `max(first, second)` | Select the greater of two values, retaining the first on a tie. |
| [`math\maximum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L74) | `maximum(items)` | Return the first maximum value; an empty source raises SequenceSize. |
| [`math\min`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L117) | `min(first, second)` | Select the lesser of two values, retaining the first on a tie. |
| [`math\minMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L131) | `minMax(first, second)` | Return both original values in nondecreasing order. |
| [`math\minimum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L66) | `minimum(items)` | Return the first minimum value; an empty source raises SequenceSize. |
| [`math\product`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L38) | `product(items, initial)` | Multiply numeric elements starting from the `initial` record. The default `(1 record)` points to `{int 1}`; see [`call\record`](call.en.md). |
| [`math\sign`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L150) | `sign(value)` | Return int -1, 0 or 1 for the sign of an ordered numeric value. |
| [`math\sum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L30) | `sum(items, initial)` | Sum numeric elements starting from the `initial` record. The default `(0 record)` points to `{int 0}`; see [`call\record`](call.en.md). |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Trigonometric functions](#purpose-trigonometry)
- [Powers, roots and special functions](#purpose-transcendental)
- [Complex arithmetic](#purpose-complex)
- [Polynomial evaluation](#purpose-polynomials)
- [Random numbers and distributions](#purpose-random)
- [Procedural noise](#purpose-noise)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting

**Arguments:** `v`, `x` — Order `v` and real argument `x` of the Struve function.

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L400)

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number tested for finiteness, NaN or sign. In `copysign`, `x` supplies the magnitude. |
| `y` | In `copysign`, `y` supplies the result sign. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L44813) — Copy the sign of one floating-point value to another.
- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L44874) — Copy the sign of one floating-point value to another.
- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L44804)
- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L44865)
- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L44806)
- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L44867)
- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L506)
- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L508)
- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L510)

<a id="purpose-arithmetic"></a>
## Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `x`, `value` | Value for absolute value; the dividend in `fmod`, or the number split into integer and fractional parts in `modf`. |
| `y` | Divisor in `fmod`. In `modf`, destination for the integer part; the fractional part is returned by value. |
| `a`, `b` | Integer dividend `a` and divisor `b`; `div` forms return quotient and remainder. |
| `aa`, `bb`, `xx`, `yy0` | `aa` and `bb` are positive beta-distribution parameters; `xx` is the [0, 1] evaluation point for `incbet`, and `yy0` the [0, 1] probability for inverse `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L44892) — Compute the absolute value of `x`.
- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L44782) — Compute the absolute value of `x`
- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L44843) — Compute the absolute value of `x`
- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L44815)
- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L44876)
- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L44704) — Split `x` into integer and fractional parts
- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L44716) — Split `x` into integer and fractional parts
- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L444)
- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L305)
- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L313)
- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1206)
- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1106)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1192)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1199)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1182)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1172)
- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1160)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1145)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1133)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1118)

<a id="example-capi_611d815c6d5a9e84"></a>
### Example: `math\lmx_ea_abs`

Compute the absolute value of -17.

```lmx
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: math\lmx_ea_abs(value := value)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_bundles_extra_ea_libc\Examples\usage\run(-17)
```

Results in order: `17`.


The example check expects: `17`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L55)


<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `value`, `x` — Integer word whose bits are counted or whose neighboring power of two is found.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L44755) — Determine if a unsigned 32-bit value has exactly one bit set.
- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L44760) — Get the index of the most significant (set) bit in a 32-bit number.
- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1208)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1155)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1128)

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number to round. |
| `n`, `pw2` | Integer power-of-two exponent in `ldexp`: result is `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L44776) — Compute the ceiling of `x`.
- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L44837) — Compute the ceiling of `x`.
- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L44784) — Compute the floor of `x`.
- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L44845) — Compute the floor of `x`.
- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L44681) — Round `x` to the nearest integer representable as a long
- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L44692) — Round `x` to the nearest integer representable as a long
- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L44790) — Round `x` to the nearest integer.
- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L44851) — Round `x` to the nearest integer.
- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L44900) — Scale `x` by an integer power of two.
- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L44908) — Scale `x` by an integer power of two.
- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L44798) — Truncate `x` to an integer.
- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L44859) — Truncate `x` to an integer.
- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L420)
- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L446)
- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L59)
- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L559)
- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L482)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `xx` | Function argument. `sin`/`cos`/`tan`/`cot` accept radians, `*dg` forms accept degrees; inverse trigonometric functions return radians. |
| `y` | The y coordinate in `atan2(y, x)`, or the second leg length in `hypot(x, y)`. |
| `d`, `m`, `s` | Degrees, arcminutes and arcseconds converted to radians by `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L44770) — Compute the arc cosine of `x`.
- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L44831) — Compute the arc cosine of `x`.
- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L44772) — Compute the arc sine of `x`.
- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L44833) — Compute the arc sine of `x`.
- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L44774) — Compute the arc tangent of `x`.
- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L44824) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L44885) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L44835) — Compute the arc tangent of `x`.
- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L44778) — Compute the cosine of `x`.
- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L44839) — Compute the cosine of `x`.
- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L44792) — Compute the sine of `x`.
- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L44853) — Compute the sine of `x`.
- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L44796) — Compute the tangent of `x`.
- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L44857) — Compute the tangent of `x`.
- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L408)
- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L410)
- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L412)
- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L516)
- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L414)
- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L544)
- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L416)
- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L422)
- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L424)
- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L426)
- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L428)
- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L430)
- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L432)
- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L523)
- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L378)
- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L484)
- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L486)
- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L488)
- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L492)
- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L494)
- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L496)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Function argument, exponent, order or parameters: `pow(x, y)` computes `x^y`; `n`/`nn`/`v` give the Bessel order, and `a`/`b`/`c` parameterize beta, gamma and hypergeometric functions. |
| `ai`, `aip`, `bi`, `bip` | Four `airy` outputs: Ai, its derivative, Bi and its derivative. |
| `y0` | Probability for `igami`, the inverse complemented incomplete gamma function. |
| `ret`, `err` | `ret` receives overflow-checked addition/multiplication; `err` receives a hypergeometric-function error estimate. |
| `sign`, `type` | In `expx2`, negative `sign` selects `exp(−x²)`; otherwise the result is `exp(x²)`. `type` selects the convergence adjustment in `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L44780) — Compute the exponential of `x`.
- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L44841) — Compute the exponential of `x`.
- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L44786) — Compute the natural logarithm of `x`.
- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L44788) — Compute the base-10 logarithm of `x`.
- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L44847) — Compute the base-10 logarithm of `x`.
- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L44849) — Compute the natural logarithm of `x`.
- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L44817) — Raise `x` to the power `y`
- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L44878) — Raise `x` to the power `y`
- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L44729) — Add two integers, checking for overflow.
- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L44734)
- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L44739) — Multiply two integers, checking for overflow.
- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L44744)
- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L44794) — Compute the square root of `x`.
- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L44855) — Compute the square root of `x`.
- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L104)
- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L320)
- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L418)
- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L434)
- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L288)
- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L436)
- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L438)
- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L440)
- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L442)
- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L566)
- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L448)
- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L47)
- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L331)
- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L345)
- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L450)
- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L452)
- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L454)
- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L456)
- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L352)
- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L354)
- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L297)
- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L398)
- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L458)
- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L460)
- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L625)
- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L385)
- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L462)
- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L464)
- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L466)
- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L468)
- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L611)
- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L322)
- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L470)
- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L472)
- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L474)
- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L476)
- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L478)
- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L27)
- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L525)
- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L552)
- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L480)
- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L490)
- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L32)
- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L498)
- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L500)
- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L627)
- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L402)

<a id="example-capi_7cd9ed001749fd0e"></a>
### Example: `math\sqrt`

Compute the square root of 81 without initializing a display or an audio device.

```lmx
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: math\sqrt(x := x)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_platform_extra_sdl3\Examples\usage\run(81.0)
```

Results in order: `9.0`.


Conditions of this example:

- SDL_sqrt is a utility function and does not require SDL_Init; the native library must still be admitted for the selected platform profile.

The example check expects: `9.0`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L60)


<a id="example-capi_24f08cafb8396540"></a>
### Example: `math\erf`

Evaluate the odd error function at zero.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: math\erf(x := x)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_cephes\Examples\usage\run(0.0)
```

Results in order: `0.0`.


The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/base_cephes.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_cephes.help.lmx#L55)


<a id="purpose-complex"></a>
## Complex arithmetic

Complex operations process real and imaginary parts together. Magnitude returns a real value; arithmetic operations retain a complex result.

| Arguments | Meaning and use |
| --- | --- |
| `z`, `a`, `b` | Complex numbers with real and imaginary parts. `cmov(a, b)` copies `a` into `b`; `cneg(a)` modifies `a` in place. |
| `w`, `c` | Complex-result destination. Cephes `csub`/`cdiv` use the order `b−a` and `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L192)
- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L203)
- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L208)
- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L155)
- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L213)
- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L218)
- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L223)
- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L228)
- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L233)
- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L238)
- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L243)
- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L160)
- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L248)
- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L253)
- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L143)
- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L165)
- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L127)
- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L182)
- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L258)
- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L263)
- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L268)
- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L170)
- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L273)
- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L278)

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Evaluation point for the polynomial or series. |
| `coef`, `N` | Horner coefficients in descending powers and degree N: `polevl` reads N+1 coefficients; `p1evl` assumes the leading coefficient is 1. |
| `array`, `n` | Chebyshev-series coefficients and their count. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L72)
- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L84)
- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L89)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `k`, `n`, `p` | Event/trial counts and probability for binomial or negative-binomial distributions. |
| `x`, `y`, `y0` | CDF evaluation point or probability for the inverse function. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Shape parameters, degrees of freedom or mean of the respective distribution. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L654)
- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L656)
- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L670)
- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L339)
- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L361)
- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L363)
- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L370)
- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L132)
- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L636)
- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L638)
- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L646)
- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L341)
- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L343)
- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L391)
- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L531)
- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L658)
- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L660)
- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L662)
- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L290)
- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L537)
- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L574)
- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L576)
- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L597)
- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L604)
- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L618)
- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L590)
- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L583)

<a id="purpose-noise"></a>
## Procedural noise

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Three-dimensional noise coordinates. |
| `x_wrap`, `y_wrap`, `z_wrap` | Wrapping periods along the axes; 0 selects the default period. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Frequency/amplitude changes between octaves, octave count, ridge offset and seed. |
| `dx`, `dy`, `dz` | Destinations for coordinate derivatives of the noise. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L46881)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L46902)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L46939)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L46919)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L46956)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L46865)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L46886)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `name`, `code` — Mathematical function name and error code for the Cephes diagnostic handler.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L116)

<a id="base-operators"></a>
## Basic mathematical operators

<a id="base-arithmetic"></a>
### Expressions and numeric operations

A binary operator receives one left and one right operand. Either may be a whole group or Array. Operators with C counterparts retain the same relative precedence and associativity; additional and user-defined operations extend that table.

| Form | Action |
| --- | --- |
| `a + b`, `a - b` | Addition and subtraction. |
| `+a`, `-a` | Unary plus and negation. |
| `a * b`, `a / b` | Multiplication and division under the operands' numeric contract. |
| `a % b` | Remainder. |
| `a ** b` | Power; a chain groups to the right: `2 ** 3 ** 2` is 512. |
| `a = b`, `a != b` | Equality and inequality. |
| `a < b`, `a <= b`, `a > b`, `a >= b` | Ordering comparisons. |
| `a & b`, `a \| b`, `a ^ b` | Bitwise AND, OR and XOR. |
| `~a` | Bitwise inversion. |
| `a << n`, `a >> n` | Bit shifts. |
| `!a` | Logical negation. |
| `a && b` | Logical AND; the right side is needed when the left side is true. |
| `a \|\| b` | Logical OR; the right side is needed when the left side is false. |
| `linear(expression)` | Evaluate operations from left to right at the current grouping level. |

Power binds more tightly than a unary sign on its left and accepts one on its right: `-2 ** 2` means `-(2 ** 2)`, while `2 ** -2` means `2 ** (-2)`. Ordinary operations on Arrays work elementwise.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Here `normal = 14` and `sequential = 20`. Nested groups retain their own boundaries in both cases.

[Expression and precedence](../LMX_semantics.en.md#assignment-inside-expression) · [Operation-form contracts](../../docs/spec/OPERATION_FORMS.md)

<a id="base-updates"></a>
### Updating operations

| Form | Action |
| --- | --- |
| `+=`, `-=`, `*=`, `/=`, `%=`, `**=` | Apply the corresponding numeric operation and write the result to the left place. |
| `<<=`, `>>=`, `&=`, `^=`, `\|=` | Apply a shift or bitwise operation and write to the left place. |
| `++place`, `--place` | Change the place by one and return its new value. |
| `place++`, `place--` | Change the place by one and return its previous value. |

Compound assignment and increment select their place once.

<a id="base-array-operations"></a>
### Array and matrix forms

| Form | Action |
| --- | --- |
| `A [+] B`, `A [-] B` | Add or subtract whole matrices. |
| `[-] A` | Negate a matrix. |
| `A [*] B` | Vector, matrix or batch product. |
| `A [\] B` | Solve `A X = B` for X. |
| `A [/] B` | Solve `X B = A` for X. |
| `A [**] p` | Integer power of a square matrix. |
| `A [=] B`, `A [!=] B` | Compare whole matrices and return one Boolean value. |
| `A [* ()] B` | Outer product: the linked-axis list is explicitly empty. |
| `A [* i:j] B` | Link axes i and j and sum over their shared coordinate. |
| `A [op i=j] B` | Retain the linked axes' shared coordinate in the result. |
| `A [op i*j] B` | Combine two independent coordinates into one axis. |
| `[+ axis:] A`, `[* axis:] A` | Sum or product along the selected axis. |
| `[+ :] A` | Sum over all axes. |
| `[+ i:j] A`, `[* i:j] A` | Sum or product along the diagonal of the selected axes. |
| `[* i=j] A` | Select a diagonal without reduction. |
| `[* -> axes] A` | Permute axes. |
| `A .(d)op B` | Pass the `depth` parameter to the operation. |
| `fuse(expression)` | Execute the expression through a selected supported fused-evaluation plan. |

Here `op` is the selected method and `axes` is a list of axis numbers. For standard Map, positive depth d traverses d outer axes; explicit 0 selects maximum depth. An absent modifier preserves the operation's default: `A * B` multiplies elements, while `A [*] B` multiplies matrices.

Axis indices start at zero. `[\]` requires A to be square and nonsingular; `[/]` requires that of B. Factorization, inverse-matrix and matrix-function methods belong to [`math\linear`](math-linear.en.md).

[Array operations](../LMX_semantics.en.md#array-operations) · [Full matrix contracts](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.en.md)

[All operator groups](../operators.en.md)
