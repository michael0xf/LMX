# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math`.

Scalar functions take numbers; sequence operations combine several values into a result. Matrix and element-wise language forms appear in the final section; named matrix methods are covered under linear algebra.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L20) | Elementary and special mathematical functions, including probability distributions. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L52898) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1271) | Strings, memory and portable standard-library operations. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L50477) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [A `sqrt` wrapper: argument validation and handling `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm2#L7)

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

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L55884)

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number tested for finiteness, NaN or sign. In `copysign`, `x` supplies the magnitude. |
| `y` | In `copysign`, `y` supplies the result sign. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L55747) — Copy the sign of one floating-point value to another.
- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L55748) — Copy the sign of one floating-point value to another.
- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L55799)
- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L55800)
- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L55801)
- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L55802)
- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L55798)
- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L1216)
- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L55862)

<a id="purpose-arithmetic"></a>
## Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `x`, `value` | Value for absolute value; the dividend in `fmod`, or the number split into integer and fractional parts in `modf`. |
| `y` | Divisor in `fmod`. In `modf`, destination for the integer part; the fractional part is returned by value. |
| `a`, `b` | Integer dividend `a` and divisor `b`; `div` forms return quotient and remainder. |
| `aa`, `bb`, `xx`, `yy0` | `aa` and `bb` are positive beta-distribution parameters; `xx` is the [0, 1] evaluation point for `incbet`, and `yy0` the [0, 1] probability for inverse `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L55705) — Compute the absolute value of `x`.
- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L55772) — Compute the absolute value of `x`
- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L55773) — Compute the absolute value of `x`
- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L55779)
- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L55780)
- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L55839) — Split `x` into integer and fractional parts
- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L55840) — Split `x` into integer and fractional parts
- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L1193)
- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L55796)
- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L55797)
- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L55818)
- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L55819)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L55820)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L55821)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L55825)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L55826)
- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L55827)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L55828)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L55829)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L55830)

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

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L55703) — Determine if a unsigned 32-bit value has exactly one bit set.
- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L55704) — Get the index of the most significant (set) bit in a 32-bit number.
- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L55822)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L55823)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L55824)

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number to round. |
| `n`, `pw2` | Integer power-of-two exponent in `ldexp`: result is `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L55736) — Compute the ceiling of `x`.
- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L55737) — Compute the ceiling of `x`.
- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L55777) — Compute the floor of `x`.
- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L55778) — Compute the floor of `x`.
- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L55837) — Round `x` to the nearest integer representable as a long
- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L55838) — Round `x` to the nearest integer representable as a long
- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L55858) — Round `x` to the nearest integer.
- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L55859) — Round `x` to the nearest integer.
- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L55860) — Scale `x` by an integer power of two.
- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L55861) — Scale `x` by an integer power of two.
- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L55890) — Truncate `x` to an integer.
- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L55891) — Truncate `x` to an integer.
- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L1162)
- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L1197)
- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L55781)
- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L55816)
- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L1252)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `xx` | Function argument. `sin`/`cos`/`tan`/`cot` accept radians, `*dg` forms accept degrees; inverse trigonometric functions return radians. |
| `y` | The y coordinate in `atan2(y, x)`, or the second leg length in `hypot(x, y)`. |
| `d`, `m`, `s` | Degrees, arcminutes and arcseconds converted to radians by `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L55706) — Compute the arc cosine of `x`.
- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L55707) — Compute the arc cosine of `x`.
- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L55710) — Compute the arc sine of `x`.
- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L55711) — Compute the arc sine of `x`.
- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L55713) — Compute the arc tangent of `x`.
- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L55714) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L55715) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L55716) — Compute the arc tangent of `x`.
- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L55749) — Compute the cosine of `x`.
- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L55751) — Compute the cosine of `x`.
- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L55863) — Compute the sine of `x`.
- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L55865) — Compute the sine of `x`.
- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L55885) — Compute the tangent of `x`.
- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L55887) — Compute the tangent of `x`.
- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L1136)
- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L55708)
- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L1139)
- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L55712)
- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L1141)
- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L1142)
- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L55717)
- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L1172)
- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L55750)
- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L55752)
- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L55753)
- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L55754)
- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L55755)
- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L55788)
- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L55857)
- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L1254)
- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L55864)
- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L55866)
- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L1263)
- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L55886)
- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L55888)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Function argument, exponent, order or parameters: `pow(x, y)` computes `x^y`; `n`/`nn`/`v` give the Bessel order, and `a`/`b`/`c` parameterize beta, gamma and hypergeometric functions. |
| `ai`, `aip`, `bi`, `bip` | Four `airy` outputs: Ai, its derivative, Bi and its derivative. |
| `y0` | Probability for `igami`, the inverse complemented incomplete gamma function. |
| `ret`, `err` | `ret` receives overflow-checked addition/multiplication; `err` receives a hypergeometric-function error estimate. |
| `sign`, `type` | In `expx2`, negative `sign` selects `exp(−x²)`; otherwise the result is `exp(x²)`. `type` selects the convergence adjustment in `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L55766) — Compute the exponential of `x`.
- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L55769) — Compute the exponential of `x`.
- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L55831) — Compute the natural logarithm of `x`.
- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L55832) — Compute the base-10 logarithm of `x`.
- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L55833) — Compute the base-10 logarithm of `x`.
- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L55836) — Compute the natural logarithm of `x`.
- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L55853) — Raise `x` to the power `y`
- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L55854) — Raise `x` to the power `y`
- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L55867) — Add two integers, checking for overflow.
- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L55868)
- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L55869) — Multiply two integers, checking for overflow.
- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L55870)
- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L55873) — Compute the square root of `x`.
- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L55874) — Compute the square root of `x`.
- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L55709)
- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L55721)
- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L55731)
- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L55764)
- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L55765)
- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L1188)
- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L55767)
- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L55768)
- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L55770)
- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L55771)
- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L55782)
- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L55785)
- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L55786)
- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L55787)
- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L55789)
- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L55790)
- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L55791)
- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L55792)
- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L55793)
- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L55794)
- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L55795)
- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L55803)
- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L55804)
- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L55805)
- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L55806)
- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L55807)
- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L55808)
- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L55809)
- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L55810)
- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L55811)
- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L55812)
- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L55815)
- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L55817)
- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L1232)
- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L1233)
- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L55834)
- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L55835)
- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L55847)
- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L1248)
- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L55855)
- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L55856)
- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L1259)
- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L55889)
- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L55892)
- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L55893)
- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L55894)
- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L55895)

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

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L55723)
- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L55724)
- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L55725)
- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L55726)
- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L55727)
- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L55728)
- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L55729)
- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L55730)
- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L55732)
- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L55733)
- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L55734)
- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L55735)
- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L55738)
- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L55743)
- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L55744)
- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L55745)
- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L55746)
- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L55756)
- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L55757)
- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L55758)
- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L55759)
- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L55760)
- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L55761)
- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L55762)

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Evaluation point for the polynomial or series. |
| `coef`, `N` | Horner coefficients in descending powers and degree N: `polevl` reads N+1 coefficients; `p1evl` assumes the leading coefficient is 1. |
| `array`, `n` | Chebyshev-series coefficients and their count. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L55739)
- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L55848)
- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L55852)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `k`, `n`, `p` | Event/trial counts and probability for binomial or negative-binomial distributions. |
| `x`, `y`, `y0` | CDF evaluation point or probability for the inverse function. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Shape parameters, degrees of freedom or mean of the respective distribution. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L55718)
- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L55719)
- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L55720)
- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L55722)
- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L55740)
- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L55741)
- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L55742)
- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L55763)
- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L55774)
- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L55775)
- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L55776)
- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L55783)
- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L55784)
- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L55813)
- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L55814)
- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L55842)
- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L55843)
- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L55844)
- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L55845)
- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L55846)
- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L55849)
- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L55850)
- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L55851)
- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L55871)
- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L55872)
- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L55882)
- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L55883)

<a id="purpose-noise"></a>
## Procedural noise

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Three-dimensional noise coordinates. |
| `x_wrap`, `y_wrap`, `z_wrap` | Wrapping periods along the axes; 0 selects the default period. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Frequency/amplitude changes between octaves, octave count, ridge offset and seed. |
| `dx`, `dy`, `dz` | Destinations for coordinate derivatives of the noise. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L55875)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L55876)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L55877)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L55878)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L55879)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L55880)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L55881)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `name`, `code` — Mathematical function name and error code for the Cephes diagnostic handler.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L55841)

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
