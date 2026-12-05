# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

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

- `math\lmx_cephes_struve`

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

- `math\SDL_copysign` — Copy the sign of one floating-point value to another.
- `math\SDL_copysignf` — Copy the sign of one floating-point value to another.
- `math\SDL_isinf`
- `math\SDL_isinff`
- `math\SDL_isnan`
- `math\SDL_isnanf`
- `math\lmx_cephes_isfinite`
- `math\lmx_cephes_isnan`
- `math\lmx_cephes_signbit`

<a id="purpose-arithmetic"></a>
## Arithmetic

- `math\SDL_abs` — Compute the absolute value of `x`.
- `math\SDL_fabs` — Compute the absolute value of `x`
- `math\SDL_fabsf` — Compute the absolute value of `x`
- `math\SDL_fmod`
- `math\SDL_fmodf`
- `math\SDL_modf` — Split `x` into integer and fractional parts
- `math\SDL_modff` — Split `x` into integer and fractional parts
- `math\lmx_cephes_fabs`
- `math\lmx_cephes_incbet`
- `math\lmx_cephes_incbi`
- `math\lmx_ea_abs`
- `math\lmx_ea_div`
- `math\lmx_ea_fabs`
- `math\lmx_ea_fabsf`
- `math\lmx_ea_imaxabs`
- `math\lmx_ea_imaxdiv`
- `math\lmx_ea_labs`
- `math\lmx_ea_ldiv`
- `math\lmx_ea_llabs`
- `math\lmx_ea_lldiv`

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

- `math\SDL_HasExactlyOneBitSet32` — Determine if a unsigned 32-bit value has exactly one bit set.
- `math\SDL_MostSignificantBitIndex32` — Get the index of the most significant (set) bit in a 32-bit number.
- `math\lmx_ea_fls`
- `math\lmx_ea_flsl`
- `math\lmx_ea_flsll`

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

- `math\SDL_ceil` — Compute the ceiling of `x`.
- `math\SDL_ceilf` — Compute the ceiling of `x`.
- `math\SDL_floor` — Compute the floor of `x`.
- `math\SDL_floorf` — Compute the floor of `x`.
- `math\SDL_lround` — Round `x` to the nearest integer representable as a long
- `math\SDL_lroundf` — Round `x` to the nearest integer representable as a long
- `math\SDL_round` — Round `x` to the nearest integer.
- `math\SDL_roundf` — Round `x` to the nearest integer.
- `math\SDL_scalbn` — Scale `x` by an integer power of two.
- `math\SDL_scalbnf` — Scale `x` by an integer power of two.
- `math\SDL_trunc` — Truncate `x` to an integer.
- `math\SDL_truncf` — Truncate `x` to an integer.
- `math\lmx_cephes_ceil`
- `math\lmx_cephes_floor`
- `math\lmx_cephes_frexp`
- `math\lmx_cephes_ldexp`
- `math\lmx_cephes_round`

<a id="purpose-trigonometry"></a>
## Trigonometric functions

- `math\SDL_acos` — Compute the arc cosine of `x`.
- `math\SDL_acosf` — Compute the arc cosine of `x`.
- `math\SDL_asin` — Compute the arc sine of `x`.
- `math\SDL_asinf` — Compute the arc sine of `x`.
- `math\SDL_atan` — Compute the arc tangent of `x`.
- `math\SDL_atan2` — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- `math\SDL_atan2f` — Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.
- `math\SDL_atanf` — Compute the arc tangent of `x`.
- `math\SDL_cos` — Compute the cosine of `x`.
- `math\SDL_cosf` — Compute the cosine of `x`.
- `math\SDL_sin` — Compute the sine of `x`.
- `math\SDL_sinf` — Compute the sine of `x`.
- `math\SDL_tan` — Compute the tangent of `x`.
- `math\SDL_tanf` — Compute the tangent of `x`.
- `math\lmx_cephes_acos`
- `math\lmx_cephes_acosh`
- `math\lmx_cephes_asin`
- `math\lmx_cephes_asinh`
- `math\lmx_cephes_atan`
- `math\lmx_cephes_atan2`
- `math\lmx_cephes_atanh`
- `math\lmx_cephes_cos`
- `math\lmx_cephes_cosdg`
- `math\lmx_cephes_cosh`
- `math\lmx_cephes_cosm1`
- `math\lmx_cephes_cot`
- `math\lmx_cephes_cotdg`
- `math\lmx_cephes_hypot`
- `math\lmx_cephes_radian`
- `math\lmx_cephes_sin`
- `math\lmx_cephes_sindg`
- `math\lmx_cephes_sinh`
- `math\lmx_cephes_tan`
- `math\lmx_cephes_tandg`
- `math\lmx_cephes_tanh`

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- `math\SDL_exp` — Compute the exponential of `x`.
- `math\SDL_expf` — Compute the exponential of `x`.
- `math\SDL_log` — Compute the natural logarithm of `x`.
- `math\SDL_log10` — Compute the base-10 logarithm of `x`.
- `math\SDL_log10f` — Compute the base-10 logarithm of `x`.
- `math\SDL_logf` — Compute the natural logarithm of `x`.
- `math\SDL_pow` — Raise `x` to the power `y`
- `math\SDL_powf` — Raise `x` to the power `y`
- `math\SDL_size_add_check_overflow` — Add two integers, checking for overflow.
- `math\SDL_size_add_check_overflow_builtin`
- `math\SDL_size_mul_check_overflow` — Multiply two integers, checking for overflow.
- `math\SDL_size_mul_check_overflow_builtin`
- `math\SDL_sqrt` — Compute the square root of `x`.
- `math\SDL_sqrtf` — Compute the square root of `x`.
- `math\lmx_cephes_airy`
- `math\lmx_cephes_beta`
- `math\lmx_cephes_cbrt`
- `math\lmx_cephes_erf`
- `math\lmx_cephes_erfc`
- `math\lmx_cephes_exp`
- `math\lmx_cephes_exp10`
- `math\lmx_cephes_exp2`
- `math\lmx_cephes_expm1`
- `math\lmx_cephes_expx2`
- `math\lmx_cephes_gamma`
- `math\lmx_cephes_hyp2f0`
- `math\lmx_cephes_hyp2f1`
- `math\lmx_cephes_hyperg`
- `math\lmx_cephes_i0`
- `math\lmx_cephes_i0e`
- `math\lmx_cephes_i1`
- `math\lmx_cephes_i1e`
- `math\lmx_cephes_igam`
- `math\lmx_cephes_igamc`
- `math\lmx_cephes_igami`
- `math\lmx_cephes_iv`
- `math\lmx_cephes_j0`
- `math\lmx_cephes_j1`
- `math\lmx_cephes_jn`
- `math\lmx_cephes_jv`
- `math\lmx_cephes_k0`
- `math\lmx_cephes_k0e`
- `math\lmx_cephes_k1`
- `math\lmx_cephes_k1e`
- `math\lmx_cephes_kn`
- `math\lmx_cephes_lbeta`
- `math\lmx_cephes_lgam`
- `math\lmx_cephes_log`
- `math\lmx_cephes_log10`
- `math\lmx_cephes_log1p`
- `math\lmx_cephes_log2`
- `math\lmx_cephes_onef2`
- `math\lmx_cephes_pow`
- `math\lmx_cephes_powi`
- `math\lmx_cephes_psi`
- `math\lmx_cephes_sqrt`
- `math\lmx_cephes_threef0`
- `math\lmx_cephes_y0`
- `math\lmx_cephes_y1`
- `math\lmx_cephes_yn`
- `math\lmx_cephes_yv`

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

- `math\lmx_cephes_cabs`
- `math\lmx_cephes_cacos`
- `math\lmx_cephes_cacosh`
- `math\lmx_cephes_cadd`
- `math\lmx_cephes_casin`
- `math\lmx_cephes_casinh`
- `math\lmx_cephes_catan`
- `math\lmx_cephes_catanh`
- `math\lmx_cephes_ccos`
- `math\lmx_cephes_ccosh`
- `math\lmx_cephes_ccot`
- `math\lmx_cephes_cdiv`
- `math\lmx_cephes_cexp`
- `math\lmx_cephes_clog`
- `math\lmx_cephes_cmov`
- `math\lmx_cephes_cmul`
- `math\lmx_cephes_cneg`
- `math\lmx_cephes_cpow`
- `math\lmx_cephes_csin`
- `math\lmx_cephes_csinh`
- `math\lmx_cephes_csqrt`
- `math\lmx_cephes_csub`
- `math\lmx_cephes_ctan`
- `math\lmx_cephes_ctanh`

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

- `math\lmx_cephes_chbevl`
- `math\lmx_cephes_p1evl`
- `math\lmx_cephes_polevl`

<a id="purpose-random"></a>
## Random numbers and distributions

- `math\lmx_cephes_bdtr`
- `math\lmx_cephes_bdtrc`
- `math\lmx_cephes_bdtri`
- `math\lmx_cephes_btdtr`
- `math\lmx_cephes_chdtr`
- `math\lmx_cephes_chdtrc`
- `math\lmx_cephes_chdtri`
- `math\lmx_cephes_drand`
- `math\lmx_cephes_fdtr`
- `math\lmx_cephes_fdtrc`
- `math\lmx_cephes_fdtri`
- `math\lmx_cephes_gdtr`
- `math\lmx_cephes_gdtrc`
- `math\lmx_cephes_kolmogi`
- `math\lmx_cephes_kolmogorov`
- `math\lmx_cephes_nbdtr`
- `math\lmx_cephes_nbdtrc`
- `math\lmx_cephes_nbdtri`
- `math\lmx_cephes_ndtr`
- `math\lmx_cephes_ndtri`
- `math\lmx_cephes_pdtr`
- `math\lmx_cephes_pdtrc`
- `math\lmx_cephes_pdtri`
- `math\lmx_cephes_smirnov`
- `math\lmx_cephes_smirnovi`
- `math\lmx_cephes_stdtr`
- `math\lmx_cephes_stdtri`

<a id="purpose-noise"></a>
## Procedural noise

- `math\stb_perlin_fbm_noise3`
- `math\stb_perlin_noise3`
- `math\stb_perlin_noise3_derivatives`
- `math\stb_perlin_noise3_seed`
- `math\stb_perlin_noise3_wrap_nonpow2`
- `math\stb_perlin_ridge_noise3`
- `math\stb_perlin_turbulence_noise3`

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

- `math\lmx_cephes_mtherr`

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
