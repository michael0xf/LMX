# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Group: `math`.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_cephes.lm3) | [Catalog](../../docs/core_catalog/catalog/base_cephes.lmx) |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`math\lmx_cephes_struve`](../../docs/core_catalog/catalog/base_cephes.lmx#L172)

<a id="purpose-comparison"></a>
## Comparison and number classification

- [`math\SDL_copysign`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6216) — Copy the sign of one floating-point value to another.
- [`math\SDL_copysignf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6217) — Copy the sign of one floating-point value to another.
- [`math\SDL_isinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6278)
- [`math\SDL_isinff`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6279)
- [`math\SDL_isnan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6281)
- [`math\SDL_isnanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6282)
- [`math\lmx_cephes_isfinite`](../../docs/core_catalog/catalog/base_cephes.lmx#L125)
- [`math\lmx_cephes_isnan`](../../docs/core_catalog/catalog/base_cephes.lmx#L126)
- [`math\lmx_cephes_signbit`](../../docs/core_catalog/catalog/base_cephes.lmx#L163)

<a id="purpose-arithmetic"></a>
## Arithmetic

- [`math\SDL_abs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6188) — Compute the absolute value of `x`.
- [`math\SDL_fabs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6226) — Compute the absolute value of `x`
- [`math\SDL_fabsf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6227) — Compute the absolute value of `x`
- [`math\SDL_fmod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6230)
- [`math\SDL_fmodf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6231)
- [`math\SDL_modf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6308) — Split `x` into integer and fractional parts
- [`math\SDL_modff`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6309) — Split `x` into integer and fractional parts
- [`math\lmx_cephes_fabs`](../../docs/core_catalog/catalog/base_cephes.lmx#L103)
- [`math\lmx_cephes_incbet`](../../docs/core_catalog/catalog/base_cephes.lmx#L123)
- [`math\lmx_cephes_incbi`](../../docs/core_catalog/catalog/base_cephes.lmx#L124)
- [`math\lmx_ea_abs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L44)
- [`math\lmx_ea_div`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L47)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L48)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L49)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L55)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L56)
- [`math\lmx_ea_labs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L82)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L83)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L84)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L85)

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

The example check expects: `17`.

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx)

<a id="purpose-bits"></a>
## Bit operations and shifts

- [`math\SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5442) — Determine if a unsigned 32-bit value has exactly one bit set.
- [`math\SDL_MostSignificantBitIndex32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5624) — Get the index of the most significant (set) bit in a 32-bit number.
- [`math\lmx_ea_fls`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L50)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L51)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L52)

<a id="purpose-rounding"></a>
## Rounding and precision

- [`math\SDL_ceil`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6211) — Compute the ceiling of `x`.
- [`math\SDL_ceilf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6212) — Compute the ceiling of `x`.
- [`math\SDL_floor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6228) — Compute the floor of `x`.
- [`math\SDL_floorf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6229) — Compute the floor of `x`.
- [`math\SDL_lround`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6294) — Round `x` to the nearest integer representable as a long
- [`math\SDL_lroundf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6295) — Round `x` to the nearest integer representable as a long
- [`math\SDL_round`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6324) — Round `x` to the nearest integer.
- [`math\SDL_roundf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6325) — Round `x` to the nearest integer.
- [`math\SDL_scalbn`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6326) — Scale `x` by an integer power of two.
- [`math\SDL_scalbnf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6327) — Scale `x` by an integer power of two.
- [`math\SDL_trunc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6382) — Truncate `x` to an integer.
- [`math\SDL_truncf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6383) — Truncate `x` to an integer.
- [`math\lmx_cephes_ceil`](../../docs/core_catalog/catalog/base_cephes.lmx#L72)
- [`math\lmx_cephes_floor`](../../docs/core_catalog/catalog/base_cephes.lmx#L107)
- [`math\lmx_cephes_frexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L108)
- [`math\lmx_cephes_ldexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L140)
- [`math\lmx_cephes_round`](../../docs/core_catalog/catalog/base_cephes.lmx#L162)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

- [`math\SDL_acos`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6189) — Compute the arc cosine of `x`.
- [`math\SDL_acosf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6190) — Compute the arc cosine of `x`.
- [`math\SDL_asin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6194) — Compute the arc sine of `x`.
- [`math\SDL_asinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6195) — Compute the arc sine of `x`.
- [`math\SDL_atan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6201) — Compute the arc tangent of `x`.
- [`math\SDL_atan2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6202) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\SDL_atan2f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6203) — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- [`math\SDL_atanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6204) — Compute the arc tangent of `x`.
- [`math\SDL_cos`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6218) — Compute the cosine of `x`.
- [`math\SDL_cosf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6219) — Compute the cosine of `x`.
- [`math\SDL_sin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6329) — Compute the sine of `x`.
- [`math\SDL_sinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6330) — Compute the sine of `x`.
- [`math\SDL_tan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6378) — Compute the tangent of `x`.
- [`math\SDL_tanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6379) — Compute the tangent of `x`.
- [`math\lmx_cephes_acos`](../../docs/core_catalog/catalog/base_cephes.lmx#L46)
- [`math\lmx_cephes_acosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L47)
- [`math\lmx_cephes_asin`](../../docs/core_catalog/catalog/base_cephes.lmx#L49)
- [`math\lmx_cephes_asinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L50)
- [`math\lmx_cephes_atan`](../../docs/core_catalog/catalog/base_cephes.lmx#L51)
- [`math\lmx_cephes_atan2`](../../docs/core_catalog/catalog/base_cephes.lmx#L52)
- [`math\lmx_cephes_atanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L53)
- [`math\lmx_cephes_cos`](../../docs/core_catalog/catalog/base_cephes.lmx#L82)
- [`math\lmx_cephes_cosdg`](../../docs/core_catalog/catalog/base_cephes.lmx#L83)
- [`math\lmx_cephes_cosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L84)
- [`math\lmx_cephes_cosm1`](../../docs/core_catalog/catalog/base_cephes.lmx#L85)
- [`math\lmx_cephes_cot`](../../docs/core_catalog/catalog/base_cephes.lmx#L86)
- [`math\lmx_cephes_cotdg`](../../docs/core_catalog/catalog/base_cephes.lmx#L87)
- [`math\lmx_cephes_hypot`](../../docs/core_catalog/catalog/base_cephes.lmx#L115)
- [`math\lmx_cephes_radian`](../../docs/core_catalog/catalog/base_cephes.lmx#L161)
- [`math\lmx_cephes_sin`](../../docs/core_catalog/catalog/base_cephes.lmx#L164)
- [`math\lmx_cephes_sindg`](../../docs/core_catalog/catalog/base_cephes.lmx#L165)
- [`math\lmx_cephes_sinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L166)
- [`math\lmx_cephes_tan`](../../docs/core_catalog/catalog/base_cephes.lmx#L173)
- [`math\lmx_cephes_tandg`](../../docs/core_catalog/catalog/base_cephes.lmx#L174)
- [`math\lmx_cephes_tanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L175)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- [`math\SDL_exp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6224) — Compute the exponential of `x`.
- [`math\SDL_expf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6225) — Compute the exponential of `x`.
- [`math\SDL_log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6290) — Compute the natural logarithm of `x`.
- [`math\SDL_log10`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6291) — Compute the base-10 logarithm of `x`.
- [`math\SDL_log10f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6292) — Compute the base-10 logarithm of `x`.
- [`math\SDL_logf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6293) — Compute the natural logarithm of `x`.
- [`math\SDL_pow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6311) — Raise `x` to the power `y`
- [`math\SDL_powf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6312) — Raise `x` to the power `y`
- [`math\SDL_size_add_check_overflow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6332) — Add two integers, checking for overflow.
- [`math\SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6333)
- [`math\SDL_size_mul_check_overflow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6336) — Multiply two integers, checking for overflow.
- [`math\SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6337)
- [`math\SDL_sqrt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6340) — Compute the square root of `x`.
- [`math\SDL_sqrtf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6341) — Compute the square root of `x`.
- [`math\lmx_cephes_airy`](../../docs/core_catalog/catalog/base_cephes.lmx#L48)
- [`math\lmx_cephes_beta`](../../docs/core_catalog/catalog/base_cephes.lmx#L57)
- [`math\lmx_cephes_cbrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L67)
- [`math\lmx_cephes_erf`](../../docs/core_catalog/catalog/base_cephes.lmx#L96)
- [`math\lmx_cephes_erfc`](../../docs/core_catalog/catalog/base_cephes.lmx#L97)
- [`math\lmx_cephes_exp`](../../docs/core_catalog/catalog/base_cephes.lmx#L98)
- [`math\lmx_cephes_exp10`](../../docs/core_catalog/catalog/base_cephes.lmx#L99)
- [`math\lmx_cephes_exp2`](../../docs/core_catalog/catalog/base_cephes.lmx#L100)
- [`math\lmx_cephes_expm1`](../../docs/core_catalog/catalog/base_cephes.lmx#L101)
- [`math\lmx_cephes_expx2`](../../docs/core_catalog/catalog/base_cephes.lmx#L102)
- [`math\lmx_cephes_gamma`](../../docs/core_catalog/catalog/base_cephes.lmx#L109)
- [`math\lmx_cephes_hyp2f0`](../../docs/core_catalog/catalog/base_cephes.lmx#L112)
- [`math\lmx_cephes_hyp2f1`](../../docs/core_catalog/catalog/base_cephes.lmx#L113)
- [`math\lmx_cephes_hyperg`](../../docs/core_catalog/catalog/base_cephes.lmx#L114)
- [`math\lmx_cephes_i0`](../../docs/core_catalog/catalog/base_cephes.lmx#L116)
- [`math\lmx_cephes_i0e`](../../docs/core_catalog/catalog/base_cephes.lmx#L117)
- [`math\lmx_cephes_i1`](../../docs/core_catalog/catalog/base_cephes.lmx#L118)
- [`math\lmx_cephes_i1e`](../../docs/core_catalog/catalog/base_cephes.lmx#L119)
- [`math\lmx_cephes_igam`](../../docs/core_catalog/catalog/base_cephes.lmx#L120)
- [`math\lmx_cephes_igamc`](../../docs/core_catalog/catalog/base_cephes.lmx#L121)
- [`math\lmx_cephes_igami`](../../docs/core_catalog/catalog/base_cephes.lmx#L122)
- [`math\lmx_cephes_iv`](../../docs/core_catalog/catalog/base_cephes.lmx#L127)
- [`math\lmx_cephes_j0`](../../docs/core_catalog/catalog/base_cephes.lmx#L128)
- [`math\lmx_cephes_j1`](../../docs/core_catalog/catalog/base_cephes.lmx#L129)
- [`math\lmx_cephes_jn`](../../docs/core_catalog/catalog/base_cephes.lmx#L130)
- [`math\lmx_cephes_jv`](../../docs/core_catalog/catalog/base_cephes.lmx#L131)
- [`math\lmx_cephes_k0`](../../docs/core_catalog/catalog/base_cephes.lmx#L132)
- [`math\lmx_cephes_k0e`](../../docs/core_catalog/catalog/base_cephes.lmx#L133)
- [`math\lmx_cephes_k1`](../../docs/core_catalog/catalog/base_cephes.lmx#L134)
- [`math\lmx_cephes_k1e`](../../docs/core_catalog/catalog/base_cephes.lmx#L135)
- [`math\lmx_cephes_kn`](../../docs/core_catalog/catalog/base_cephes.lmx#L136)
- [`math\lmx_cephes_lbeta`](../../docs/core_catalog/catalog/base_cephes.lmx#L139)
- [`math\lmx_cephes_lgam`](../../docs/core_catalog/catalog/base_cephes.lmx#L141)
- [`math\lmx_cephes_log`](../../docs/core_catalog/catalog/base_cephes.lmx#L142)
- [`math\lmx_cephes_log10`](../../docs/core_catalog/catalog/base_cephes.lmx#L143)
- [`math\lmx_cephes_log1p`](../../docs/core_catalog/catalog/base_cephes.lmx#L144)
- [`math\lmx_cephes_log2`](../../docs/core_catalog/catalog/base_cephes.lmx#L145)
- [`math\lmx_cephes_onef2`](../../docs/core_catalog/catalog/base_cephes.lmx#L152)
- [`math\lmx_cephes_pow`](../../docs/core_catalog/catalog/base_cephes.lmx#L158)
- [`math\lmx_cephes_powi`](../../docs/core_catalog/catalog/base_cephes.lmx#L159)
- [`math\lmx_cephes_psi`](../../docs/core_catalog/catalog/base_cephes.lmx#L160)
- [`math\lmx_cephes_sqrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L169)
- [`math\lmx_cephes_threef0`](../../docs/core_catalog/catalog/base_cephes.lmx#L176)
- [`math\lmx_cephes_y0`](../../docs/core_catalog/catalog/base_cephes.lmx#L177)
- [`math\lmx_cephes_y1`](../../docs/core_catalog/catalog/base_cephes.lmx#L178)
- [`math\lmx_cephes_yn`](../../docs/core_catalog/catalog/base_cephes.lmx#L179)
- [`math\lmx_cephes_yv`](../../docs/core_catalog/catalog/base_cephes.lmx#L180)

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

The example check expects: `0.0`.

[Example and result check](../../docs/core_catalog/bindings/base_cephes.help.lmx)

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

Conditions of this example:

- SDL_sqrt is a utility function and does not require SDL_Init; the native library must still be admitted for the selected platform profile.

The example check expects: `9.0`.

[Example and result check](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx)

<a id="purpose-complex"></a>
## Complex arithmetic

- [`math\lmx_cephes_cabs`](../../docs/core_catalog/catalog/base_cephes.lmx#L59)
- [`math\lmx_cephes_cacos`](../../docs/core_catalog/catalog/base_cephes.lmx#L60)
- [`math\lmx_cephes_cacosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L61)
- [`math\lmx_cephes_cadd`](../../docs/core_catalog/catalog/base_cephes.lmx#L62)
- [`math\lmx_cephes_casin`](../../docs/core_catalog/catalog/base_cephes.lmx#L63)
- [`math\lmx_cephes_casinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L64)
- [`math\lmx_cephes_catan`](../../docs/core_catalog/catalog/base_cephes.lmx#L65)
- [`math\lmx_cephes_catanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L66)
- [`math\lmx_cephes_ccos`](../../docs/core_catalog/catalog/base_cephes.lmx#L68)
- [`math\lmx_cephes_ccosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L69)
- [`math\lmx_cephes_ccot`](../../docs/core_catalog/catalog/base_cephes.lmx#L70)
- [`math\lmx_cephes_cdiv`](../../docs/core_catalog/catalog/base_cephes.lmx#L71)
- [`math\lmx_cephes_cexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L73)
- [`math\lmx_cephes_clog`](../../docs/core_catalog/catalog/base_cephes.lmx#L78)
- [`math\lmx_cephes_cmov`](../../docs/core_catalog/catalog/base_cephes.lmx#L79)
- [`math\lmx_cephes_cmul`](../../docs/core_catalog/catalog/base_cephes.lmx#L80)
- [`math\lmx_cephes_cneg`](../../docs/core_catalog/catalog/base_cephes.lmx#L81)
- [`math\lmx_cephes_cpow`](../../docs/core_catalog/catalog/base_cephes.lmx#L88)
- [`math\lmx_cephes_csin`](../../docs/core_catalog/catalog/base_cephes.lmx#L89)
- [`math\lmx_cephes_csinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L90)
- [`math\lmx_cephes_csqrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L91)
- [`math\lmx_cephes_csub`](../../docs/core_catalog/catalog/base_cephes.lmx#L92)
- [`math\lmx_cephes_ctan`](../../docs/core_catalog/catalog/base_cephes.lmx#L93)
- [`math\lmx_cephes_ctanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L94)

<a id="purpose-polynomials"></a>
## Polynomial evaluation

- [`math\lmx_cephes_chbevl`](../../docs/core_catalog/catalog/base_cephes.lmx#L74)
- [`math\lmx_cephes_p1evl`](../../docs/core_catalog/catalog/base_cephes.lmx#L153)
- [`math\lmx_cephes_polevl`](../../docs/core_catalog/catalog/base_cephes.lmx#L157)

<a id="purpose-random"></a>
## Random numbers and distributions

- [`math\lmx_cephes_bdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L54)
- [`math\lmx_cephes_bdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L55)
- [`math\lmx_cephes_bdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L56)
- [`math\lmx_cephes_btdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L58)
- [`math\lmx_cephes_chdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L75)
- [`math\lmx_cephes_chdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L76)
- [`math\lmx_cephes_chdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L77)
- [`math\lmx_cephes_drand`](../../docs/core_catalog/catalog/base_cephes.lmx#L95)
- [`math\lmx_cephes_fdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L104)
- [`math\lmx_cephes_fdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L105)
- [`math\lmx_cephes_fdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L106)
- [`math\lmx_cephes_gdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L110)
- [`math\lmx_cephes_gdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L111)
- [`math\lmx_cephes_kolmogi`](../../docs/core_catalog/catalog/base_cephes.lmx#L137)
- [`math\lmx_cephes_kolmogorov`](../../docs/core_catalog/catalog/base_cephes.lmx#L138)
- [`math\lmx_cephes_nbdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L147)
- [`math\lmx_cephes_nbdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L148)
- [`math\lmx_cephes_nbdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L149)
- [`math\lmx_cephes_ndtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L150)
- [`math\lmx_cephes_ndtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L151)
- [`math\lmx_cephes_pdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L154)
- [`math\lmx_cephes_pdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L155)
- [`math\lmx_cephes_pdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L156)
- [`math\lmx_cephes_smirnov`](../../docs/core_catalog/catalog/base_cephes.lmx#L167)
- [`math\lmx_cephes_smirnovi`](../../docs/core_catalog/catalog/base_cephes.lmx#L168)
- [`math\lmx_cephes_stdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L170)
- [`math\lmx_cephes_stdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L171)

<a id="purpose-noise"></a>
## Procedural noise

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L556)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L557)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/catalog/base_stb.lmx#L558)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/catalog/base_stb.lmx#L560)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/catalog/base_stb.lmx#L561)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L562)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L563)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

- [`math\lmx_cephes_mtherr`](../../docs/core_catalog/catalog/base_cephes.lmx#L146)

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
