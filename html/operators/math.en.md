# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math`.

Scalar functions take numbers; sequence operations combine several values into a result. Matrix and element-wise language forms appear in the final section; named matrix methods are covered under linear algebra.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L22) | Elementary and special mathematical functions, including probability distributions. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37200) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1268) | Strings, memory and portable standard-library operations. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L35011) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L233)

  **Call shape:**

  ```lm2
  math\cephes\struve(v := input_v; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e6aa6da07e327a33).

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number tested for finiteness, NaN or sign. In `copysign`, `x` supplies the magnitude. |
| `y` | In `copysign`, `y` supplies the result sign. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L35184)

  Copy the sign of one floating-point value to another.

  **Result:** the floating point value with the sign of y and the magnitude of
  x.

  **Call shape:**

  ```lm2
  math\sdl\copysign(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4807) · [SDL_stdinc.h:4831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4831)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed9461aaa7f3b238).

- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L35366)

  Copy the sign of one floating-point value to another.

  **Result:** the floating point value with the sign of y and the magnitude of
  x.

  **Call shape:**

  ```lm2
  math\sdl\copysignf(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4833) · [SDL_stdinc.h:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1034248652ff335d).

- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L35164)

  Return whether the value is infinity.

  **Result:** non-zero if the value is infinity, 0 otherwise.

  **Call shape:**

  ```lm2
  math\sdl\isinf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5195) · [SDL_stdinc.h:5207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afb5d42bf1013bce).

- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L35346)

  Return whether the value is infinity.

  **Result:** non-zero if the value is infinity, 0 otherwise.

  **Call shape:**

  ```lm2
  math\sdl\isinff(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5209) · [SDL_stdinc.h:5221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac31f8a0580bfdb9).

- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L35171)

  Return whether the value is NaN.

  **Result:** non-zero if the value is NaN, 0 otherwise.

  **Call shape:**

  ```lm2
  math\sdl\isnan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5223) · [SDL_stdinc.h:5235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5235)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44585ec9065a82ba).

- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L35353)

  Return whether the value is NaN.

  **Result:** non-zero if the value is NaN, 0 otherwise.

  **Call shape:**

  ```lm2
  math\sdl\isnanf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5237) · [SDL_stdinc.h:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5249)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_436f4a655c5e9282).

- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L487)

  **Call shape:**

  ```lm2
  math\cephes\isfinite(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_df723c3806466f09).

- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L492)

  **Call shape:**

  ```lm2
  math\cephes\isnan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fb1d2f31c3d08586).

- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L497)

  **Call shape:**

  ```lm2
  math\cephes\signbit(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_48b8519ef3f82eda).

<a id="purpose-arithmetic"></a>
## Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `x`, `value` | Value for absolute value; the dividend in `fmod`, or the number split into integer and fractional parts in `modf`. |
| `y` | Divisor in `fmod`. In `modf`, destination for the integer part; the fractional part is returned by value. |
| `a`, `b` | Integer dividend `a` and divisor `b`; `div` forms return quotient and remainder. |
| `aa`, `bb`, `xx`, `yy0` | `aa` and `bb` are positive beta-distribution parameters; `xx` is the [0, 1] evaluation point for `incbet`, and `yy0` the [0, 1] probability for inverse `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L35408)

  Compute the absolute value of `x`.

  **Result:** the absolute value of x.

  **Call shape:**

  ```lm2
  math\sdl\abs(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2111) · [SDL_stdinc.h:2121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fb4d4a0b7cbe300).

- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L35086)

  Compute the absolute value of `x`

  **Result:** the absolute value of `x`.

  **Call shape:**

  ```lm2
  math\sdl\fabs(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4979) · [SDL_stdinc.h:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4998)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6199f465e4bc162).

- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L35268)

  Compute the absolute value of `x`

  **Result:** the absolute value of `x`.

  **Call shape:**

  ```lm2
  math\sdl\fabsf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5000) · [SDL_stdinc.h:5019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5019)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db8f72160ab1d118).

- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L35192)

  Return the floating-point remainder of `x / y`

  **Result:** the remainder of `x / y`.

  **Call shape:**

  ```lm2
  math\sdl\fmod(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5135) · [SDL_stdinc.h:5163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_611bc1b2246ea11b).

- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L35374)

  Return the floating-point remainder of `x / y`

  **Result:** the remainder of `x / y`.

  **Call shape:**

  ```lm2
  math\sdl\fmodf(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5165) · [SDL_stdinc.h:5193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_967f83e3c689939f).

- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L35436)

  Split `x` into integer and fractional parts

  **Result:** the fractional part of `x`.

  **Call shape:**

  ```lm2
  math\sdl\modf(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5370) · [SDL_stdinc.h:5388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e8bcaf8eb46d4bb).

- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L35464)

  Split `x` into integer and fractional parts

  **Result:** the fractional part of `x`.

  **Call shape:**

  ```lm2
  math\sdl\modff(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5390) · [SDL_stdinc.h:5408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_261d3eec35aceebd).

- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L338)

  **Call shape:**

  ```lm2
  math\cephes\fabs(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2603c5b1ed9f2fc2).

- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L59)

  **Call shape:**

  ```lm2
  math\cephes\incbet(aa := input_aa; bb := input_bb; xx := input_xx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_be93f7badc87f7dd).

- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L72)

  **Call shape:**

  ```lm2
  math\cephes\incbi(aa := input_aa; bb := input_bb; yy0 := input_yy0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_58112c544d8114ce).

- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1388)

  **LMX example:**

  ```lm2
  math\ea_libc\lmx_ea_abs(-17)
  ```

  Source-grounded example from the component help. Expected result: 17. Execution: NOT_RUN.

  Source: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_611d815c6d5a9e84).

- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1379)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7a9c6b5ec7388ce2).

- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1357)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_fabs(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_81358cc9833f4734).

- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1367)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_fabsf(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_deabe52783243778).

- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1287)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_imaxabs(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_d2948e57fe591eb2).

- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1278)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_imaxdiv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_23d06dff8a7bf394).

- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1338)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_labs(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b72175bf5ca4bcf3).

- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1329)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_ldiv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5988ffbe970a835a).

- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1308)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_llabs(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_50165eb495cd789e).

- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1299)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_lldiv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_8d958d9728488890).

<a id="example-capi_611d815c6d5a9e84"></a>
### Example: `math\lmx_ea_abs`

Compute the absolute value of -17.

```lm2
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: math\lmx_ea_abs(value := value)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_bundles_extra_ea_libc\Examples\usage\run()
```

The check expects the native result: `17`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L53)

Test execution status: `NOT_RUN`.

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `value`, `x` — Integer word whose bits are counted or whose neighboring power of two is found.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L35021)

  Determine if a unsigned 32-bit value has exactly one bit set.

  **Result:** true if exactly one bit is set in `x`, false otherwise.

  **Call shape:**

  ```lm2
  math\sdl\HasExactlyOneBitSet32(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_bits.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L114) · [SDL_bits.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26e10e247ede6e87).

- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L35032)

  Get the index of the most significant (set) bit in a 32-bit number.

  **Result:** the index of the most significant bit, or -1 if the value is 0.

  **Call shape:**

  ```lm2
  math\sdl\MostSignificantBitIndex32(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_bits.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L48) · [SDL_bits.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df7ad6531c06b3bc).

- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1393)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_fls(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_f11f474f4e7dff2e).

- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1347)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_flsl(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2d108501493de904).

- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1317)

  **Call shape:**

  ```lm2
  math\ea_libc\lmx_ea_flsll(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e92da7a5a91c5453).

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number to round. |
| `n`, `pw2` | Integer power-of-two exponent in `ldexp`: result is `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L35065)

  Compute the ceiling of `x`.

  **Result:** the ceiling of `x`.

  **Call shape:**

  ```lm2
  math\sdl\ceil(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4751) · [SDL_stdinc.h:4777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_917272fa6c63ad0c).

- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L35247)

  Compute the ceiling of `x`.

  **Result:** the ceiling of `x`.

  **Call shape:**

  ```lm2
  math\sdl\ceilf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4779) · [SDL_stdinc.h:4805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faf8650655693c2e).

- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L35093)

  Compute the floor of `x`.

  **Result:** the floor of `x`.

  **Call shape:**

  ```lm2
  math\sdl\floor(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5021) · [SDL_stdinc.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9f89a07fda81d6d).

- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L35275)

  Compute the floor of `x`.

  **Result:** the floor of `x`.

  **Call shape:**

  ```lm2
  math\sdl\floorf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5049) · [SDL_stdinc.h:5075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b112b4894c72a85).

- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L35153)

  Round `x` to the nearest integer representable as a long

  **Result:** the nearest integer to `x`.

  **Call shape:**

  ```lm2
  math\sdl\lround(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5532) · [SDL_stdinc.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29c63771af579090).

- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L35335)

  Round `x` to the nearest integer representable as a long

  **Result:** the nearest integer to `x`.

  **Call shape:**

  ```lm2
  math\sdl\lroundf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5561) · [SDL_stdinc.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dbbb5349e84ecf1).

- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L35114)

  Round `x` to the nearest integer.

  **Result:** the nearest integer to `x`.

  **Call shape:**

  ```lm2
  math\sdl\round(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5474) · [SDL_stdinc.h:5501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5501)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0647afa0df71da8).

- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L35296)

  Round `x` to the nearest integer.

  **Result:** the nearest integer to `x`.

  **Call shape:**

  ```lm2
  math\sdl\roundf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5503) · [SDL_stdinc.h:5530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8fcd70bc14a5757).

- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L35422)

  Scale `x` by an integer power of two.

  **Result:** `x * 2^n`.

  **Call shape:**

  ```lm2
  math\sdl\scalbn(x := input_x; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5590) · [SDL_stdinc.h:5613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93f288959ec9b25e).

- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L35450)

  Scale `x` by an integer power of two.

  **Result:** `x * 2^n`.

  **Call shape:**

  ```lm2
  math\sdl\scalbnf(x := input_x; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5615) · [SDL_stdinc.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5638)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d49cf4bb74b9998).

- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L35142)

  Truncate `x` to an integer.

  **Result:** `x` truncated to an integer.

  **Call shape:**

  ```lm2
  math\sdl\trunc(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5077) · [SDL_stdinc.h:5104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eddaa15f2df2010e).

- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L35324)

  Truncate `x` to an integer.

  **Result:** `x` truncated to an integer.

  **Call shape:**

  ```lm2
  math\sdl\truncf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5106) · [SDL_stdinc.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3da1f4c6885b59d).

- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L278)

  **Call shape:**

  ```lm2
  math\cephes\ceil(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_33f193c05b17ea37).

- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L343)

  **Call shape:**

  ```lm2
  math\cephes\floor(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4865d2fab3cdfd57).

- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L695)

  **Call shape:**

  ```lm2
  math\cephes\frexp(x := input_x; pw2 := input_pw2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_0fe0ddce9b8a55e6).

- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L620)

  **Call shape:**

  ```lm2
  math\cephes\ldexp(x := input_x; pw2 := input_pw2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_5a478906bb005183).

- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L433)

  **Call shape:**

  ```lm2
  math\cephes\round(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3290dcc3350c1ec6).

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `xx` | Function argument. `sin`/`cos`/`tan`/`cot` accept radians, `*dg` forms accept degrees; inverse trigonometric functions return radians. |
| `y` | The y coordinate in `atan2(y, x)`, or the second leg length in `hypot(x, y)`. |
| `d`, `m`, `s` | Degrees, arcminutes and arcseconds converted to radians by `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L35044)

  Compute the arc cosine of `x`.

  **Result:** arc cosine of `x`, in radians.

  **Call shape:**

  ```lm2
  math\sdl\acos(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4495) · [SDL_stdinc.h:4523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee6b6391b1d342b7).

- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L35226)

  Compute the arc cosine of `x`.

  **Result:** arc cosine of `x`, in radians.

  **Call shape:**

  ```lm2
  math\sdl\acosf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4525) · [SDL_stdinc.h:4553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17363e900b48ad1f).

- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L35051)

  Compute the arc sine of `x`.

  **Result:** arc sine of `x`, in radians.

  **Call shape:**

  ```lm2
  math\sdl\asin(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4555) · [SDL_stdinc.h:4583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff02207003697789).

- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L35233)

  Compute the arc sine of `x`.

  **Result:** arc sine of `x`, in radians.

  **Call shape:**

  ```lm2
  math\sdl\asinf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4585) · [SDL_stdinc.h:4613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e628fb9435d7ed95).

- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L35058)

  Compute the arc tangent of `x`.

  **Result:** arc tangent of of `x` in radians, or 0 if `x = 0`.

  **Call shape:**

  ```lm2
  math\sdl\atan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdlib.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_stdlib.c#L23) · [SDL_stdinc.h:4615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8373998da5266bba).

- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L35214)

  Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.

  **Result:** arc tangent of of `y / x` in radians, or, if `x = 0`, either
  `-Pi/2`, `0`, or `Pi/2`, depending on the value of `y`.

  **Call shape:**

  ```lm2
  math\sdl\atan2(y := input_y; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4679) · [SDL_stdinc.h:4713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4713)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c1b6e066586510d).

- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L35396)

  Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.

  **Result:** arc tangent of of `y / x` in radians, or, if `x = 0`, either
  `-Pi/2`, `0`, or `Pi/2`, depending on the value of `y`.

  **Call shape:**

  ```lm2
  math\sdl\atan2f(y := input_y; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4715) · [SDL_stdinc.h:4749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9df00d4294977000).

- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L35240)

  Compute the arc tangent of `x`.

  **Result:** arc tangent of of `x` in radians, or 0 if `x = 0`.

  **Call shape:**

  ```lm2
  math\sdl\atanf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4647) · [SDL_stdinc.h:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4677)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d7cca72ee289d82).

- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L35072)

  Compute the cosine of `x`.

  **Result:** cosine of `x`.

  **Call shape:**

  ```lm2
  math\sdl\cos(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4859) · [SDL_stdinc.h:4885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05ceb9666eb3abe4).

- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L35254)

  Compute the cosine of `x`.

  **Result:** cosine of `x`.

  **Call shape:**

  ```lm2
  math\sdl\cosf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4887) · [SDL_stdinc.h:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fe87ea73a1263b8).

- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L35121)

  Compute the sine of `x`.

  **Result:** sine of `x`.

  **Call shape:**

  ```lm2
  math\sdl\sin(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5640) · [SDL_stdinc.h:5666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b173df46fb211d1f).

- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L35303)

  Compute the sine of `x`.

  **Result:** sine of `x`.

  **Call shape:**

  ```lm2
  math\sdl\sinf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5668) · [SDL_stdinc.h:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5694)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7b4214873e771f1).

- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L35135)

  Compute the tangent of `x`.

  **Result:** tangent of `x`.

  **Call shape:**

  ```lm2
  math\sdl\tan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5748) · [SDL_stdinc.h:5776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_256735740e1c4b47).

- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L35317)

  Compute the tangent of `x`.

  **Result:** tangent of `x`.

  **Call shape:**

  ```lm2
  math\sdl\tanf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5778) · [SDL_stdinc.h:5806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5806)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c20da37238de5b1).

- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L248)

  **Call shape:**

  ```lm2
  math\cephes\acos(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_d0f76abc823ccaa5).

- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L253)

  **Call shape:**

  ```lm2
  math\cephes\acosh(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_35a9f3429093c77c).

- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L258)

  **Call shape:**

  ```lm2
  math\cephes\asin(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_23f162730a07fe23).

- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L506)

  **Call shape:**

  ```lm2
  math\cephes\asinh(xx := input_xx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4145cc15c4127cb7).

- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L263)

  **Call shape:**

  ```lm2
  math\cephes\atan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a40fe436376db8ab).

- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L552)

  **Call shape:**

  ```lm2
  math\cephes\atan2(y := input_y; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_24adec162d878b0d).

- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L268)

  **Call shape:**

  ```lm2
  math\cephes\atanh(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_978f960de1e59f21).

- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L283)

  **Call shape:**

  ```lm2
  math\cephes\cos(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_103ea02e017b27e8).

- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L288)

  **Call shape:**

  ```lm2
  math\cephes\cosdg(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3b1a44b875dcf302).

- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L293)

  **Call shape:**

  ```lm2
  math\cephes\cosh(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_762e6f1f1531a4a1).

- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L298)

  **Call shape:**

  ```lm2
  math\cephes\cosm1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_800edf20ab65f556).

- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L303)

  **Call shape:**

  ```lm2
  math\cephes\cot(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_20613088699937fa).

- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L308)

  **Call shape:**

  ```lm2
  math\cephes\cotdg(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ac1e6f999e920703).

- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L517)

  **Call shape:**

  ```lm2
  math\cephes\hypot(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_20a89ab2d387434d).

- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L196)

  **Call shape:**

  ```lm2
  math\cephes\radian(d := input_d; m := input_m; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b34f901217b6203d).

- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L438)

  **Call shape:**

  ```lm2
  math\cephes\sin(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_094c01a96c8b3ba0).

- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L443)

  **Call shape:**

  ```lm2
  math\cephes\sindg(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e5fb67267e74e3fb).

- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L448)

  **Call shape:**

  ```lm2
  math\cephes\sinh(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e158425d03ad201f).

- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L458)

  **Call shape:**

  ```lm2
  math\cephes\tan(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3ae68267f3453f3f).

- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L463)

  **Call shape:**

  ```lm2
  math\cephes\tandg(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7997c922227d0171).

- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L468)

  **Call shape:**

  ```lm2
  math\cephes\tanh(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3f7b99dcac384602).

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Function argument, exponent, order or parameters: `pow(x, y)` computes `x^y`; `n`/`nn`/`v` give the Bessel order, and `a`/`b`/`c` parameterize beta, gamma and hypergeometric functions. |
| `ai`, `aip`, `bi`, `bip` | Four `airy` outputs: Ai, its derivative, Bi and its derivative. |
| `y0` | Probability for `igami`, the inverse complemented incomplete gamma function. |
| `ret`, `err` | `ret` receives overflow-checked addition/multiplication; `err` receives a hypergeometric-function error estimate. |
| `sign`, `type` | In `expx2`, negative `sign` selects `exp(−x²)`; otherwise the result is `exp(x²)`. `type` selects the convergence adjustment in `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L35079)

  Compute the exponential of `x`.

  **Result:** value of `e^x`.

  **Call shape:**

  ```lm2
  math\sdl\exp(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4915) · [SDL_stdinc.h:4945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a35528d0998d0fe).

- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L35261)

  Compute the exponential of `x`.

  **Result:** value of `e^x`.

  **Call shape:**

  ```lm2
  math\sdl\expf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4947) · [SDL_stdinc.h:4977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4977)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_662b52111ee7bb69).

- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L35100)

  Compute the natural logarithm of `x`.

  **Result:** the natural logarithm of `x`.

  **Call shape:**

  ```lm2
  math\sdl\log(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5251) · [SDL_stdinc.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_825ccdf3542c4810).

- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L35107)

  Compute the base-10 logarithm of `x`.

  **Result:** the logarithm of `x`.

  **Call shape:**

  ```lm2
  math\sdl\log10(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5310) · [SDL_stdinc.h:5338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb6c2e16ee969c36).

- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L35282)

  Compute the base-10 logarithm of `x`.

  **Result:** the logarithm of `x`.

  **Call shape:**

  ```lm2
  math\sdl\log10f(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5340) · [SDL_stdinc.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_517d3d24100297d0).

- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L35289)

  Compute the natural logarithm of `x`.

  **Result:** the natural logarithm of `x`.

  **Call shape:**

  ```lm2
  math\sdl\logf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5281) · [SDL_stdinc.h:5308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80a7b2204e2fa6c8).

- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L35200)

  Raise `x` to the power `y`

  **Result:** `x` raised to the power `y`.

  **Call shape:**

  ```lm2
  math\sdl\pow(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5410) · [SDL_stdinc.h:5440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c9cb8ccd0e102ae).

- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L35382)

  Raise `x` to the power `y`

  **Result:** `x` raised to the power `y`.

  **Call shape:**

  ```lm2
  math\sdl\powf(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5442) · [SDL_stdinc.h:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb339d9740740de7).

- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L35480)

  Add two integers, checking for overflow.

  **Result:** false on overflow, true if result is added without overflow.

  **Call shape:**

  ```lm2
  math\sdl\size_add_check_overflow(a := input_a; b := input_b; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:6117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6117) · [SDL_stdinc.h:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e49291e35864a44).

- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L35489)

  This needs to be wrapped in an inline rather than being a direct #define, the same as the call to __builtin_mul_overflow() above.

  **Call shape:**

  ```lm2
  math\sdl\size_add_check_overflow_builtin(a := input_a; b := input_b; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:6145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6145) · [SDL_stdinc.h:6147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcd709730f631ad8).

- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L35498)

  Multiply two integers, checking for overflow.

  **Result:** false on overflow, true if result is multiplied without overflow.

  **Call shape:**

  ```lm2
  math\sdl\size_mul_check_overflow(a := input_a; b := input_b; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:6078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6078) · [SDL_stdinc.h:6095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6095)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b3c71e9704cbe86).

- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L35507)

  This needs to be wrapped in an inline rather than being a direct #define, because __builtin_mul_overflow() is type-generic, but we want to be consistent about interpreting a and b as size_t.

  **Call shape:**

  ```lm2
  math\sdl\size_mul_check_overflow_builtin(a := input_a; b := input_b; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:6106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6106) · [SDL_stdinc.h:6109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cdbe3944ea49f52).

- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L35128)

  Compute the square root of `x`.

  **Result:** square root of `x`.

  **LMX example:**

  ```lm2
  math\sdl\sqrt(81.0)
  ```

  Source-grounded example from the component help. Expected result: 9.0. Execution: NOT_RUN.

  Source: [SDL_stdinc.h:5696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5696) · [SDL_stdinc.h:5720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cd9ed001749fd0e).

- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L35310)

  Compute the square root of `x`.

  **Result:** square root of `x`.

  **Call shape:**

  ```lm2
  math\sdl\sqrtf(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:5722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5722) · [SDL_stdinc.h:5746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_187058960e793da9).

- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L683)

  **Call shape:**

  ```lm2
  math\cephes\airy(x := input_x; ai := input_ai; aip := input_aip; bi := input_bi; bip := input_bip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4471672649e43562).

- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L83)

  **Call shape:**

  ```lm2
  math\cephes\beta(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3d4cb6851988156f).

- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L273)

  **Call shape:**

  ```lm2
  math\cephes\cbrt(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_86d2aa733a3ead84).

- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L313)

  **LMX example:**

  ```lm2
  math\cephes\erf(0.0)
  ```

  Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

  Source: [lmx_cephes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_24f08cafb8396540).

- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L30)

  **Call shape:**

  ```lm2
  math\cephes\erfc(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2244a9b566f386bc).

- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L318)

  **Call shape:**

  ```lm2
  math\cephes\exp(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3a27dd670e4aa6a9).

- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L323)

  **Call shape:**

  ```lm2
  math\cephes\exp10(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_97202826a3bde671).

- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L328)

  **Call shape:**

  ```lm2
  math\cephes\exp2(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c88e9af4ff5e26f6).

- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L333)

  **Call shape:**

  ```lm2
  math\cephes\expm1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_967acf6696dc27a8).

- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L631)

  **Call shape:**

  ```lm2
  math\cephes\expx2(x := input_x; sign := input_sign)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_0bbde0c5eb7d50c6).

- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L348)

  **Call shape:**

  ```lm2
  math\cephes\gamma(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_6bf54a6c5d8fab87).

- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L597)

  **Call shape:**

  ```lm2
  math\cephes\hyp2f0(a := input_a; b := input_b; x := input_x; type := input_type; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c15fae9fbbe95bd2).

- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L104)

  **Call shape:**

  ```lm2
  math\cephes\hyp2f1(a := input_a; b := input_b; c := input_c; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_50287f84c7eb321c).

- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L138)

  **Call shape:**

  ```lm2
  math\cephes\hyperg(a := input_a; b := input_b; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2ab82dd99bb7d232).

- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L353)

  **Call shape:**

  ```lm2
  math\cephes\i0(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7b69cf027ab912fc).

- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L358)

  **Call shape:**

  ```lm2
  math\cephes\i0e(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_59ef14d2fa826279).

- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L363)

  **Call shape:**

  ```lm2
  math\cephes\i1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b394033154b56874).

- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L368)

  **Call shape:**

  ```lm2
  math\cephes\i1e(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f40f329e00ddff66).

- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L149)

  **Call shape:**

  ```lm2
  math\cephes\igam(a := input_a; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ed9f71827176b4eb).

- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L155)

  **Call shape:**

  ```lm2
  math\cephes\igamc(a := input_a; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ff5664c65ac90418).

- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L46)

  **Call shape:**

  ```lm2
  math\cephes\igami(a := input_a; y0 := input_y0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_30214e8682b4a6d1).

- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L227)

  **Call shape:**

  ```lm2
  math\cephes\iv(v := input_v; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4c2d3f6dc47dd96f).

- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L373)

  **Call shape:**

  ```lm2
  math\cephes\j0(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_616cc384f435c862).

- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L378)

  **Call shape:**

  ```lm2
  math\cephes\j1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fde57f70be327a65).

- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L790)

  **Call shape:**

  ```lm2
  math\cephes\jn(n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_017328047092df67).

- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L207)

  **Call shape:**

  ```lm2
  math\cephes\jv(n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fbe34eb57b8fec77).

- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L383)

  **Call shape:**

  ```lm2
  math\cephes\k0(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8a8f219dc59e0f23).

- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L388)

  **Call shape:**

  ```lm2
  math\cephes\k0e(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7783b2f99901ada6).

- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L393)

  **Call shape:**

  ```lm2
  math\cephes\k1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_082329147ff27dab).

- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L398)

  **Call shape:**

  ```lm2
  math\cephes\k1e(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fe3606bfbf803200).

- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L768)

  **Call shape:**

  ```lm2
  math\cephes\kn(nn := input_nn; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1f8627eb51453e62).

- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L89)

  **Call shape:**

  ```lm2
  math\cephes\lbeta(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c9fb036b4deff8fa).

- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L403)

  **Call shape:**

  ```lm2
  math\cephes\lgam(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_80a79e8e9c782b07).

- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L408)

  **Call shape:**

  ```lm2
  math\cephes\log(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b3a357fa97b30a34).

- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L413)

  **Call shape:**

  ```lm2
  math\cephes\log10(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_edf5bff2e4c2e8d0).

- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L418)

  **Call shape:**

  ```lm2
  math\cephes\log1p(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ac06760dd65e0edb).

- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L423)

  **Call shape:**

  ```lm2
  math\cephes\log2(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8e816e1b7f7cfe00).

- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L570)

  **Call shape:**

  ```lm2
  math\cephes\onef2(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3887f01ee3306290).

- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L523)

  **Call shape:**

  ```lm2
  math\cephes\pow(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e6847b79377ea5d9).

- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L609)

  **Call shape:**

  ```lm2
  math\cephes\powi(x := input_x; nn := input_nn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3e15da4c096424a9).

- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L428)

  **Call shape:**

  ```lm2
  math\cephes\psi(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9c1524978f2145f9).

- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L453)

  **Call shape:**

  ```lm2
  math\cephes\sqrt(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ea061486af6a4996).

- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L579)

  **Call shape:**

  ```lm2
  math\cephes\threef0(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b682b2a0c3c3a97c).

- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L473)

  **Call shape:**

  ```lm2
  math\cephes\y0(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_85e7ada6e657044e).

- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L478)

  **Call shape:**

  ```lm2
  math\cephes\y1(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_978dd0d6fe5fa5f7).

- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L796)

  **Call shape:**

  ```lm2
  math\cephes\yn(n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a8eb03180ce9191b).

- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L239)

  **Call shape:**

  ```lm2
  math\cephes\yv(v := input_v; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8c7bbe4f67ddc74f).

<a id="example-capi_7cd9ed001749fd0e"></a>
### Example: `math\sqrt`

Compute the square root of 81 without initializing a display or an audio device.

```lm2
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: math\sqrt(x := x)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_platform_extra_sdl3\Examples\usage\run()
```

Conditions of this example:

- SDL_sqrt is a utility function and does not require SDL_Init; the native library must still be admitted for the selected platform profile.

The check expects the native result: `9.0`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L58)

Test execution status: `NOT_RUN`.

<a id="example-capi_24f08cafb8396540"></a>
### Example: `math\erf`

Evaluate the odd error function at zero.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: math\erf(x := x)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_cephes\Examples\usage\run()
```

The check expects the native result: `0.0`.

[LMX example](../../docs/core_catalog/bindings/base_cephes.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_cephes.help.lm2#L53)

Test execution status: `NOT_RUN`.

<a id="purpose-complex"></a>
## Complex arithmetic

Complex operations process real and imaginary parts together. Magnitude returns a real value; arithmetic operations retain a complex result.

| Arguments | Meaning and use |
| --- | --- |
| `z`, `a`, `b` | Complex numbers with real and imaginary parts. `cmov(a, b)` copies `a` into `b`; `cneg(a)` modifies `a` in place. |
| `w`, `c` | Complex-result destination. Cephes `csub`/`cdiv` use the order `b−a` and `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L970)

  **Call shape:**

  ```lm2
  math\cephes\cabs(z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c97bb84f7b8a882e).

- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L980)

  **Call shape:**

  ```lm2
  math\cephes\cacos(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4b1dc55e36f737b4).

- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L986)

  **Call shape:**

  ```lm2
  math\cephes\cacosh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_039f19eaace562ba).

- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L928)

  **Call shape:**

  ```lm2
  math\cephes\cadd(a := input_a; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1891ff982e551417).

- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L992)

  **Call shape:**

  ```lm2
  math\cephes\casin(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a4023a9b571e4acf).

- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L998)

  **Call shape:**

  ```lm2
  math\cephes\casinh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8db993ade65f90c8).

- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L1004)

  **Call shape:**

  ```lm2
  math\cephes\catan(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_780145de0f7f77a2).

- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L1010)

  **Call shape:**

  ```lm2
  math\cephes\catanh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9d6ff6c332ef7299).

- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L1016)

  **Call shape:**

  ```lm2
  math\cephes\ccos(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9f23fa66d705619d).

- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L1022)

  **Call shape:**

  ```lm2
  math\cephes\ccosh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f4edcf6aa4e1abbb).

- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L1028)

  **Call shape:**

  ```lm2
  math\cephes\ccot(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_21d837b2e725e75e).

- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L935)

  **Call shape:**

  ```lm2
  math\cephes\cdiv(a := input_a; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_849cbfc54ee1a1ad).

- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L1034)

  **Call shape:**

  ```lm2
  math\cephes\cexp(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_64ce623adcbb719c).

- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L1040)

  **Call shape:**

  ```lm2
  math\cephes\clog(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1bd2a7b9cb6cd14d).

- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L907)

  **Call shape:**

  ```lm2
  math\cephes\cmov(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b0d7f99d1ecf9620).

- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L942)

  **Call shape:**

  ```lm2
  math\cephes\cmul(a := input_a; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4a7215282768c204).

- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L916)

  **Call shape:**

  ```lm2
  math\cephes\cneg(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_38193f032414c977).

- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L961)

  **Call shape:**

  ```lm2
  math\cephes\cpow(a := input_a; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2cdb10261f5d1854).

- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L1046)

  **Call shape:**

  ```lm2
  math\cephes\csin(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_27e9f2e9c2935760).

- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L1052)

  **Call shape:**

  ```lm2
  math\cephes\csinh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_87b33880182eb270).

- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L1058)

  **Call shape:**

  ```lm2
  math\cephes\csqrt(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fa5883bd46bf232c).

- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L949)

  **Call shape:**

  ```lm2
  math\cephes\csub(a := input_a; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_476aee6ffab92ca6).

- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L1064)

  **Call shape:**

  ```lm2
  math\cephes\ctan(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a0e696bf7526bb41).

- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L1070)

  **Call shape:**

  ```lm2
  math\cephes\ctanh(z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_d851703cf6a9eb23).

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Evaluation point for the polynomial or series. |
| `coef`, `N` | Horner coefficients in descending powers and degree N: `polevl` reads N+1 coefficients; `p1evl` assumes the leading coefficient is 1. |
| `array`, `n` | Chebyshev-series coefficients and their count. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L645)

  **Call shape:**

  ```lm2
  math\cephes\chbevl(x := input_x; array := input_array; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_66074631b0733a60).

- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L658)

  **Call shape:**

  ```lm2
  math\cephes\p1evl(x := input_x; coef := input_coef; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a055bd6490b30c33).

- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L665)

  **Call shape:**

  ```lm2
  math\cephes\polevl(x := input_x; coef := input_coef; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_36c7d9582c3b9667).

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `k`, `n`, `p` | Event/trial counts and probability for binomial or negative-binomial distributions. |
| `x`, `y`, `y0` | CDF evaluation point or probability for the inverse function. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Shape parameters, degrees of freedom or mean of the respective distribution. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L843)

  **Call shape:**

  ```lm2
  math\cephes\bdtr(k := input_k; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_944098d887a1b712).

- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L850)

  **Call shape:**

  ```lm2
  math\cephes\bdtrc(k := input_k; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_cade60fb8ada0294).

- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L884)

  **Call shape:**

  ```lm2
  math\cephes\bdtri(k := input_k; n := input_n; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b89a6ce7ab3a785c).

- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L117)

  **Call shape:**

  ```lm2
  math\cephes\btdtr(a := input_a; b := input_b; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_97ca91320d4524d0).

- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L166)

  **Call shape:**

  ```lm2
  math\cephes\chdtr(df := input_df; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4b624741c193ecc4).

- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L172)

  **Call shape:**

  ```lm2
  math\cephes\chdtrc(df := input_df; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7bd4717bd33137aa).

- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L183)

  **Call shape:**

  ```lm2
  math\cephes\chdtri(df := input_df; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_604d86165337f9ca).

- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L1080)

  **Call shape:**

  ```lm2
  math\cephes\drand(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_abc34594e0e81356).

- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L810)

  **Call shape:**

  ```lm2
  math\cephes\fdtr(ia := input_ia; ib := input_ib; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c453e31f54c0feda).

- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L817)

  **Call shape:**

  ```lm2
  math\cephes\fdtrc(ia := input_ia; ib := input_ib; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_996fbef5919c8956).

- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L830)

  **Call shape:**

  ```lm2
  math\cephes\fdtri(ia := input_ia; ib := input_ib; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_dcae7805832092b5).

- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L124)

  **Call shape:**

  ```lm2
  math\cephes\gdtr(a := input_a; b := input_b; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_41ebe945bc9f9968).

- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L131)

  **Call shape:**

  ```lm2
  math\cephes\gdtrc(a := input_a; b := input_b; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_566a23eb87d7595d).

- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L216)

  **Call shape:**

  ```lm2
  math\cephes\kolmogi(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8d0c572c6f8a0a5f).

- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L532)

  **Call shape:**

  ```lm2
  math\cephes\kolmogorov(y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_352d21b2df962a7b).

- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L857)

  **Call shape:**

  ```lm2
  math\cephes\nbdtr(k := input_k; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ea507ad91d925964).

- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L864)

  **Call shape:**

  ```lm2
  math\cephes\nbdtrc(k := input_k; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7807d590b7e6205e).

- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L871)

  **Call shape:**

  ```lm2
  math\cephes\nbdtri(k := input_k; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b073c73baa3ee385).

- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L35)

  **Call shape:**

  ```lm2
  math\cephes\ndtr(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b6c2d7ef91645c69).

- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L541)

  **Call shape:**

  ```lm2
  math\cephes\ndtri(y0 := input_y0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f95e398fdfa64a9a).

- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L707)

  **Call shape:**

  ```lm2
  math\cephes\pdtr(k := input_k; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_16fdb4ea79d2f459).

- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L713)

  **Call shape:**

  ```lm2
  math\cephes\pdtrc(k := input_k; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_091c70c14424b659).

- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L746)

  **Call shape:**

  ```lm2
  math\cephes\pdtri(k := input_k; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a5ad1332305dd793).

- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L757)

  **Call shape:**

  ```lm2
  math\cephes\smirnov(n := input_n; e := input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a81ee6f87fe5c0a3).

- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L779)

  **Call shape:**

  ```lm2
  math\cephes\smirnovi(n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_63f7fc0bed4fb38b).

- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L735)

  **Call shape:**

  ```lm2
  math\cephes\stdtr(k := input_k; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_bf6f05ddc57f5e64).

- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L724)

  **Call shape:**

  ```lm2
  math\cephes\stdtri(k := input_k; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e26c6f443f5d18d0).

<a id="purpose-noise"></a>
## Procedural noise

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Three-dimensional noise coordinates. |
| `x_wrap`, `y_wrap`, `z_wrap` | Wrapping periods along the axes; 0 selects the default period. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Frequency/amplitude changes between octaves, octave count, ridge offset and seed. |
| `dx`, `dy`, `dz` | Destinations for coordinate derivatives of the noise. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L37240)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_fbm_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:121](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f1c35c9c4e3f33b4).

- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L37270)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_noise3(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:111](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_43db81fc6c524cbf).

- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L37342)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_noise3_derivatives(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed; dx := input_dx; dy := input_dy; dz := input_dz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:119](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_31e77bc04acc5963).

- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L37314)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_noise3_seed(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1ce1760ce1111811).

- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L37292)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_noise3_wrap_nonpow2(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:118](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_83d6ee6775c718ed).

- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L37220)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_ridge_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; offset := input_offset; octaves := input_octaves)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6193233e15f55521).

- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L37250)

  **Call shape:**

  ```lm2
  math\stb\stb_perlin_turbulence_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_perlin.h:122](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8740dbae905613df).

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `name`, `code` — Mathematical function name and error code for the Cephes diagnostic handler.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L896)

  **Call shape:**

  ```lm2
  math\cephes\mtherr(name := input_name; code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_cephes.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2a187df77e099022).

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
