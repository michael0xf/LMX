# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math`.

Scalar functions take numbers; sequence operations combine several values into a result. Matrix and element-wise language forms appear in the final section; named matrix methods are covered under linear algebra.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_cephes.lm3) | Elementary and special mathematical functions, including probability distributions. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Strings, memory and portable standard-library operations. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [A `sqrt` wrapper: argument validation and handling `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm3#L7)

### Argument validation in a wrapper

The wrapper validates its argument before the native call. The `return` declaration sits beside parameter `value`, and the caller handles `NumericDomain`. `SqrtExampleClient\run()` returns `3.0`.

```lmx
L2:
    include: "<math.h>"

mathExample:
    sqrtContext:
        double: value
        required: value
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

- [`math\lmx_cephes_struve`](../../docs/core_catalog/bindings/base_cephes.lm3#L1120)

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number tested for finiteness, NaN or sign. In `copysign`, `x` supplies the magnitude. |
| `y` | In `copysign`, `y` supplies the result sign. |

- [`math\SDL_copysign`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41984) — Copy the sign of one floating-point value to another.
- [`math\SDL_copysignf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41993) — Copy the sign of one floating-point value to another.
- [`math\SDL_isinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42144)
- [`math\SDL_isinff`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42152)
- [`math\SDL_isnan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42168)
- [`math\SDL_isnanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42176)
- [`math\lmx_cephes_isfinite`](../../docs/core_catalog/bindings/base_cephes.lm3#L753)
- [`math\lmx_cephes_isnan`](../../docs/core_catalog/bindings/base_cephes.lm3#L761)
- [`math\lmx_cephes_signbit`](../../docs/core_catalog/bindings/base_cephes.lm3#L1044)

<a id="purpose-arithmetic"></a>
## Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `x`, `value` | Value for absolute value; the dividend in `fmod`, or the number split into integer and fractional parts in `modf`. |
| `y` | Divisor in `fmod`. In `modf`, destination for the integer part; the fractional part is returned by value. |
| `a`, `b` | Integer dividend `a` and divisor `b`; `div` forms return quotient and remainder. |
| `aa`, `bb`, `xx`, `yy0` | `aa` and `bb` are positive beta-distribution parameters; `xx` is the [0, 1] evaluation point for `incbet`, and `yy0` the [0, 1] probability for inverse `incbi`. |

- [`math\SDL_abs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41894) — Compute the absolute value of `x`.
- [`math\SDL_fabs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42034) — Compute the absolute value of `x`
- [`math\SDL_fabsf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42042) — Compute the absolute value of `x`
- [`math\SDL_fmod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42066)
- [`math\SDL_fmodf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42075)
- [`math\SDL_modf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57915) — Split `x` into integer and fractional parts
- [`math\SDL_modff`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57928) — Split `x` into integer and fractional parts
- [`math\lmx_cephes_fabs`](../../docs/core_catalog/bindings/base_cephes.lm3#L570)
- [`math\lmx_cephes_incbet`](../../docs/core_catalog/bindings/base_cephes.lm3#L733)
- [`math\lmx_cephes_incbi`](../../docs/core_catalog/bindings/base_cephes.lm3#L743)
- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L532)
- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L736)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L540)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L548)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L804)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L816)
- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L973)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L985)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L998)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1010)

<a id="example-capi_611d815c6d5a9e84"></a>
### Example: `math\lmx_ea_abs`

Compute the absolute value of -17.

```lmx
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: C99Direct_capi_611d815c6d5a9e84\invoke(value := value)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_bundles_extra_ea_libc\Examples\usage\run(-17)
```

Results in order: `17`.


The example check expects: `17`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L53)


<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `value`, `x` — Integer word whose bits are counted or whose neighboring power of two is found.

- [`math\SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50916) — Determine if a unsigned 32-bit value has exactly one bit set.
- [`math\SDL_MostSignificantBitIndex32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52039) — Get the index of the most significant (set) bit in a 32-bit number.
- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L556)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L749)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L761)

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number to round. |
| `n`, `pw2` | Integer power-of-two exponent in `ldexp`: result is `x × 2^n`. |

- [`math\SDL_ceil`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41968) — Compute the ceiling of `x`.
- [`math\SDL_ceilf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41976) — Compute the ceiling of `x`.
- [`math\SDL_floor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42050) — Compute the floor of `x`.
- [`math\SDL_floorf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42058) — Compute the floor of `x`.
- [`math\SDL_lround`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57782) — Round `x` to the nearest integer representable as a long
- [`math\SDL_lroundf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57794) — Round `x` to the nearest integer representable as a long
- [`math\SDL_round`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42280) — Round `x` to the nearest integer.
- [`math\SDL_roundf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42288) — Round `x` to the nearest integer.
- [`math\SDL_scalbn`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42296) — Scale `x` by an integer power of two.
- [`math\SDL_scalbnf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42305) — Scale `x` by an integer power of two.
- [`math\SDL_trunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42378) — Truncate `x` to an integer.
- [`math\SDL_truncf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42386) — Truncate `x` to an integer.
- [`math\lmx_cephes_ceil`](../../docs/core_catalog/bindings/base_cephes.lm3#L430)
- [`math\lmx_cephes_floor`](../../docs/core_catalog/bindings/base_cephes.lm3#L608)
- [`math\lmx_cephes_frexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L1546)
- [`math\lmx_cephes_ldexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L878)
- [`math\lmx_cephes_round`](../../docs/core_catalog/bindings/base_cephes.lm3#L1036)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `xx` | Function argument. `sin`/`cos`/`tan`/`cot` accept radians, `*dg` forms accept degrees; inverse trigonometric functions return radians. |
| `y` | The y coordinate in `atan2(y, x)`, or the second leg length in `hypot(x, y)`. |
| `d`, `m`, `s` | Degrees, arcminutes and arcseconds converted to radians by `radian`. |

- [`math\SDL_acos`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41902) — Compute the arc cosine of `x`.
- [`math\SDL_acosf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41910) — Compute the arc cosine of `x`.
- [`math\SDL_asin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41918) — Compute the arc sine of `x`.
- [`math\SDL_asinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41926) — Compute the arc sine of `x`.
- [`math\SDL_atan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41934) — Compute the arc tangent of `x`.
- [`math\SDL_atan2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41942) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\SDL_atan2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41951) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\SDL_atanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41960) — Compute the arc tangent of `x`.
- [`math\SDL_cos`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42002) — Compute the cosine of `x`.
- [`math\SDL_cosf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42010) — Compute the cosine of `x`.
- [`math\SDL_sin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42314) — Compute the sine of `x`.
- [`math\SDL_sinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42322) — Compute the sine of `x`.
- [`math\SDL_tan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42346) — Compute the tangent of `x`.
- [`math\SDL_tanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42354) — Compute the tangent of `x`.
- [`math\lmx_cephes_acos`](../../docs/core_catalog/bindings/base_cephes.lm3#L316)
- [`math\lmx_cephes_acosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L324)
- [`math\lmx_cephes_asin`](../../docs/core_catalog/bindings/base_cephes.lm3#L332)
- [`math\lmx_cephes_asinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L340)
- [`math\lmx_cephes_atan`](../../docs/core_catalog/bindings/base_cephes.lm3#L348)
- [`math\lmx_cephes_atan2`](../../docs/core_catalog/bindings/base_cephes.lm3#L356)
- [`math\lmx_cephes_atanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L365)
- [`math\lmx_cephes_cos`](../../docs/core_catalog/bindings/base_cephes.lm3#L465)
- [`math\lmx_cephes_cosdg`](../../docs/core_catalog/bindings/base_cephes.lm3#L473)
- [`math\lmx_cephes_cosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L481)
- [`math\lmx_cephes_cosm1`](../../docs/core_catalog/bindings/base_cephes.lm3#L489)
- [`math\lmx_cephes_cot`](../../docs/core_catalog/bindings/base_cephes.lm3#L497)
- [`math\lmx_cephes_cotdg`](../../docs/core_catalog/bindings/base_cephes.lm3#L505)
- [`math\lmx_cephes_hypot`](../../docs/core_catalog/bindings/base_cephes.lm3#L665)
- [`math\lmx_cephes_radian`](../../docs/core_catalog/bindings/base_cephes.lm3#L1026)
- [`math\lmx_cephes_sin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1052)
- [`math\lmx_cephes_sindg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1060)
- [`math\lmx_cephes_sinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1068)
- [`math\lmx_cephes_tan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1129)
- [`math\lmx_cephes_tandg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1137)
- [`math\lmx_cephes_tanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1145)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Function argument, exponent, order or parameters: `pow(x, y)` computes `x^y`; `n`/`nn`/`v` give the Bessel order, and `a`/`b`/`c` parameterize beta, gamma and hypergeometric functions. |
| `ai`, `aip`, `bi`, `bip` | Four `airy` outputs: Ai, its derivative, Bi and its derivative. |
| `y0` | Probability for `igami`, the inverse complemented incomplete gamma function. |
| `ret`, `err` | `ret` receives overflow-checked addition/multiplication; `err` receives a hypergeometric-function error estimate. |
| `sign`, `type` | In `expx2`, negative `sign` selects `exp(−x²)`; otherwise the result is `exp(x²)`. `type` selects the convergence adjustment in `hyp2f0`. |

- [`math\SDL_exp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42018) — Compute the exponential of `x`.
- [`math\SDL_expf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42026) — Compute the exponential of `x`.
- [`math\SDL_log`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42224) — Compute the natural logarithm of `x`.
- [`math\SDL_log10`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42232) — Compute the base-10 logarithm of `x`.
- [`math\SDL_log10f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42240) — Compute the base-10 logarithm of `x`.
- [`math\SDL_logf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42248) — Compute the natural logarithm of `x`.
- [`math\SDL_pow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42256) — Raise `x` to the power `y`
- [`math\SDL_powf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42265) — Raise `x` to the power `y`
- [`math\SDL_size_add_check_overflow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58073) — Add two integers, checking for overflow.
- [`math\SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58087)
- [`math\SDL_size_mul_check_overflow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58101) — Multiply two integers, checking for overflow.
- [`math\SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58115)
- [`math\SDL_sqrt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42330) — Compute the square root of `x`.
- [`math\SDL_sqrtf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42338) — Compute the square root of `x`.
- [`math\lmx_cephes_airy`](../../docs/core_catalog/bindings/base_cephes.lm3#L1189)
- [`math\lmx_cephes_beta`](../../docs/core_catalog/bindings/base_cephes.lm3#L403)
- [`math\lmx_cephes_cbrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L422)
- [`math\lmx_cephes_erf`](../../docs/core_catalog/bindings/base_cephes.lm3#L513)
- [`math\lmx_cephes_erfc`](../../docs/core_catalog/bindings/base_cephes.lm3#L521)
- [`math\lmx_cephes_exp`](../../docs/core_catalog/bindings/base_cephes.lm3#L529)
- [`math\lmx_cephes_exp10`](../../docs/core_catalog/bindings/base_cephes.lm3#L537)
- [`math\lmx_cephes_exp2`](../../docs/core_catalog/bindings/base_cephes.lm3#L545)
- [`math\lmx_cephes_expm1`](../../docs/core_catalog/bindings/base_cephes.lm3#L553)
- [`math\lmx_cephes_expx2`](../../docs/core_catalog/bindings/base_cephes.lm3#L561)
- [`math\lmx_cephes_gamma`](../../docs/core_catalog/bindings/base_cephes.lm3#L616)
- [`math\lmx_cephes_hyp2f0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1559)
- [`math\lmx_cephes_hyp2f1`](../../docs/core_catalog/bindings/base_cephes.lm3#L644)
- [`math\lmx_cephes_hyperg`](../../docs/core_catalog/bindings/base_cephes.lm3#L655)
- [`math\lmx_cephes_i0`](../../docs/core_catalog/bindings/base_cephes.lm3#L674)
- [`math\lmx_cephes_i0e`](../../docs/core_catalog/bindings/base_cephes.lm3#L682)
- [`math\lmx_cephes_i1`](../../docs/core_catalog/bindings/base_cephes.lm3#L690)
- [`math\lmx_cephes_i1e`](../../docs/core_catalog/bindings/base_cephes.lm3#L698)
- [`math\lmx_cephes_igam`](../../docs/core_catalog/bindings/base_cephes.lm3#L706)
- [`math\lmx_cephes_igamc`](../../docs/core_catalog/bindings/base_cephes.lm3#L715)
- [`math\lmx_cephes_igami`](../../docs/core_catalog/bindings/base_cephes.lm3#L724)
- [`math\lmx_cephes_iv`](../../docs/core_catalog/bindings/base_cephes.lm3#L769)
- [`math\lmx_cephes_j0`](../../docs/core_catalog/bindings/base_cephes.lm3#L778)
- [`math\lmx_cephes_j1`](../../docs/core_catalog/bindings/base_cephes.lm3#L786)
- [`math\lmx_cephes_jn`](../../docs/core_catalog/bindings/base_cephes.lm3#L794)
- [`math\lmx_cephes_jv`](../../docs/core_catalog/bindings/base_cephes.lm3#L803)
- [`math\lmx_cephes_k0`](../../docs/core_catalog/bindings/base_cephes.lm3#L812)
- [`math\lmx_cephes_k0e`](../../docs/core_catalog/bindings/base_cephes.lm3#L820)
- [`math\lmx_cephes_k1`](../../docs/core_catalog/bindings/base_cephes.lm3#L828)
- [`math\lmx_cephes_k1e`](../../docs/core_catalog/bindings/base_cephes.lm3#L836)
- [`math\lmx_cephes_kn`](../../docs/core_catalog/bindings/base_cephes.lm3#L844)
- [`math\lmx_cephes_lbeta`](../../docs/core_catalog/bindings/base_cephes.lm3#L869)
- [`math\lmx_cephes_lgam`](../../docs/core_catalog/bindings/base_cephes.lm3#L887)
- [`math\lmx_cephes_log`](../../docs/core_catalog/bindings/base_cephes.lm3#L895)
- [`math\lmx_cephes_log10`](../../docs/core_catalog/bindings/base_cephes.lm3#L903)
- [`math\lmx_cephes_log1p`](../../docs/core_catalog/bindings/base_cephes.lm3#L911)
- [`math\lmx_cephes_log2`](../../docs/core_catalog/bindings/base_cephes.lm3#L919)
- [`math\lmx_cephes_onef2`](../../docs/core_catalog/bindings/base_cephes.lm3#L1588)
- [`math\lmx_cephes_pow`](../../docs/core_catalog/bindings/base_cephes.lm3#L1000)
- [`math\lmx_cephes_powi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1009)
- [`math\lmx_cephes_psi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1018)
- [`math\lmx_cephes_sqrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L1094)
- [`math\lmx_cephes_threef0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1632)
- [`math\lmx_cephes_y0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1153)
- [`math\lmx_cephes_y1`](../../docs/core_catalog/bindings/base_cephes.lm3#L1161)
- [`math\lmx_cephes_yn`](../../docs/core_catalog/bindings/base_cephes.lm3#L1169)
- [`math\lmx_cephes_yv`](../../docs/core_catalog/bindings/base_cephes.lm3#L1178)

<a id="example-capi_7cd9ed001749fd0e"></a>
### Example: `math\SDL_sqrt`

Compute the square root of 81 without initializing a display or an audio device.

```lmx
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: C99Direct_capi_7cd9ed001749fd0e\invoke(x := x)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_platform_extra_sdl3\Examples\usage\run(81.0)
```

Results in order: `9.0`.


Conditions of this example:

- SDL_sqrt is a utility function and does not require SDL_Init; the native library must still be admitted for the selected platform profile.

The example check expects: `9.0`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L58)


<a id="example-capi_24f08cafb8396540"></a>
### Example: `math\lmx_cephes_erf`

Evaluate the odd error function at zero.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: C99Direct_capi_24f08cafb8396540\invoke(x := x)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_cephes\Examples\usage\run(0.0)
```

Results in order: `0.0`.


The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/base_cephes.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_cephes.help.lmx#L53)


<a id="purpose-complex"></a>
## Complex arithmetic

Complex operations process real and imaginary parts together. Magnitude returns a real value; arithmetic operations retain a complex result.

| Arguments | Meaning and use |
| --- | --- |
| `z`, `a`, `b` | Complex numbers with real and imaginary parts. `cmov(a, b)` copies `a` into `b`; `cneg(a)` modifies `a` in place. |
| `w`, `c` | Complex-result destination. Cephes `csub`/`cdiv` use the order `b−a` and `b/a`. |

- [`math\lmx_cephes_cabs`](../../docs/core_catalog/bindings/base_cephes.lm3#L1205)
- [`math\lmx_cephes_cacos`](../../docs/core_catalog/bindings/base_cephes.lm3#L1217)
- [`math\lmx_cephes_cacosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1230)
- [`math\lmx_cephes_cadd`](../../docs/core_catalog/bindings/base_cephes.lm3#L1243)
- [`math\lmx_cephes_casin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1257)
- [`math\lmx_cephes_casinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1270)
- [`math\lmx_cephes_catan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1283)
- [`math\lmx_cephes_catanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1296)
- [`math\lmx_cephes_ccos`](../../docs/core_catalog/bindings/base_cephes.lm3#L1309)
- [`math\lmx_cephes_ccosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1322)
- [`math\lmx_cephes_ccot`](../../docs/core_catalog/bindings/base_cephes.lm3#L1335)
- [`math\lmx_cephes_cdiv`](../../docs/core_catalog/bindings/base_cephes.lm3#L1348)
- [`math\lmx_cephes_cexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L1362)
- [`math\lmx_cephes_clog`](../../docs/core_catalog/bindings/base_cephes.lm3#L1389)
- [`math\lmx_cephes_cmov`](../../docs/core_catalog/bindings/base_cephes.lm3#L1402)
- [`math\lmx_cephes_cmul`](../../docs/core_catalog/bindings/base_cephes.lm3#L1415)
- [`math\lmx_cephes_cneg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1429)
- [`math\lmx_cephes_cpow`](../../docs/core_catalog/bindings/base_cephes.lm3#L1441)
- [`math\lmx_cephes_csin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1455)
- [`math\lmx_cephes_csinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1468)
- [`math\lmx_cephes_csqrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L1481)
- [`math\lmx_cephes_csub`](../../docs/core_catalog/bindings/base_cephes.lm3#L1494)
- [`math\lmx_cephes_ctan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1508)
- [`math\lmx_cephes_ctanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1521)

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Evaluation point for the polynomial or series. |
| `coef`, `N` | Horner coefficients in descending powers and degree N: `polevl` reads N+1 coefficients; `p1evl` assumes the leading coefficient is 1. |
| `array`, `n` | Chebyshev-series coefficients and their count. |

- [`math\lmx_cephes_chbevl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1375)
- [`math\lmx_cephes_p1evl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1604)
- [`math\lmx_cephes_polevl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1618)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `k`, `n`, `p` | Event/trial counts and probability for binomial or negative-binomial distributions. |
| `x`, `y`, `y0` | CDF evaluation point or probability for the inverse function. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Shape parameters, degrees of freedom or mean of the respective distribution. |

- [`math\lmx_cephes_bdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L373)
- [`math\lmx_cephes_bdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L383)
- [`math\lmx_cephes_bdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L393)
- [`math\lmx_cephes_btdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L412)
- [`math\lmx_cephes_chdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L438)
- [`math\lmx_cephes_chdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L447)
- [`math\lmx_cephes_chdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L456)
- [`math\lmx_cephes_drand`](../../docs/core_catalog/bindings/base_cephes.lm3#L1534)
- [`math\lmx_cephes_fdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L578)
- [`math\lmx_cephes_fdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L588)
- [`math\lmx_cephes_fdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L598)
- [`math\lmx_cephes_gdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L624)
- [`math\lmx_cephes_gdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L634)
- [`math\lmx_cephes_kolmogi`](../../docs/core_catalog/bindings/base_cephes.lm3#L853)
- [`math\lmx_cephes_kolmogorov`](../../docs/core_catalog/bindings/base_cephes.lm3#L861)
- [`math\lmx_cephes_nbdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L927)
- [`math\lmx_cephes_nbdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L937)
- [`math\lmx_cephes_nbdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L947)
- [`math\lmx_cephes_ndtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L957)
- [`math\lmx_cephes_ndtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L965)
- [`math\lmx_cephes_pdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L973)
- [`math\lmx_cephes_pdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L982)
- [`math\lmx_cephes_pdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L991)
- [`math\lmx_cephes_smirnov`](../../docs/core_catalog/bindings/base_cephes.lm3#L1076)
- [`math\lmx_cephes_smirnovi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1085)
- [`math\lmx_cephes_stdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L1102)
- [`math\lmx_cephes_stdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L1111)

<a id="purpose-noise"></a>
## Procedural noise

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Three-dimensional noise coordinates. |
| `x_wrap`, `y_wrap`, `z_wrap` | Wrapping periods along the axes; 0 selects the default period. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Frequency/amplitude changes between octaves, octave count, ridge offset and seed. |
| `dx`, `dy`, `dz` | Destinations for coordinate derivatives of the noise. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2829)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2846)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/base_stb.lm3#L2863)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/base_stb.lm3#L2884)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/base_stb.lm3#L2902)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2920)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2938)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `name`, `code` — Mathematical function name and error code for the Cephes diagnostic handler.

- [`math\lmx_cephes_mtherr`](../../docs/core_catalog/bindings/base_cephes.lm3#L1575)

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
