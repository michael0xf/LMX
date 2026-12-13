# Mathematical operators

Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math`.

Scalar functions take numbers; sequence operations combine several values into a result. Matrix and element-wise language forms appear in the final section; named matrix methods are covered under linear algebra.

[Basic mathematical operators](#base-operators).

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Cephes | [Help](../../docs/core_catalog/bindings/base_cephes.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_cephes.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L22) | Elementary and special mathematical functions, including probability distributions. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L39718) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1294) | Strings, memory and portable standard-library operations. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37448) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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
    @: sqrt := @sqrtContext\sqrt

SqrtExampleClient:
    return: double
    run:
        return: mathExample\@\sqrt(9.0)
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

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L238)

  **Call shape [`lmx_cephes_struve`](../../docs/core_catalog/bindings/math.lm2#L238):**

  ```lm2
  math\cephes\struve(input_v input_x)
  ```

  <a id="worked-capi_e6aa6da07e327a33"></a>
  **LMX example · `lmx_cephes_struve`**

  Measure how far the result of `struve` lies from `reference`.

  ```lm2
  double: observed := math\cephes\struve(v x)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [struve.c:217 (struve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-217)

  Source: [lmx_cephes.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-138) · [LMX adapter: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e6aa6da07e327a33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-comparison"></a>
## Comparison and number classification

Comparison establishes the order of values; classification checks properties such as sign, finiteness or special values. Classification results can control the next calculation.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number tested for finiteness, NaN or sign. In `copysign`, `x` supplies the magnitude. |
| `y` | In `copysign`, `y` supplies the result sign. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L37631)

  Copy the sign of one floating-point value to another.

  **Result:** the floating point value with the sign of y and the magnitude of
  x.

  **Call shape [`SDL_copysign`](../../docs/core_catalog/bindings/math.lm2#L37631):**

  ```lm2
  math\sdl\copysign(input_x input_y)
  ```

  <a id="worked-capi_ed9461aaa7f3b238"></a>
  **LMX example · `SDL_copysign`**

  The speed is 4.5 m/s and a negative number indicates the direction.

  ```lm2
  DirectedSpeed:
      return: double
      run:
          double: speed := 4.5
          double: direction := -1.0
          return: math\sdl\copysign(speed direction)
  ```

  The velocity along this axis is −4.5 m/s.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of copysign is that ``copysign(x, y) = abs(x) * sign(y)``.

  Domain: `-INF <= x <= INF`, ``-INF <= y <= f``

  Range: `-INF <= z <= INF`

  This function operates on double-precision floating point values, use
  SDL_copysignf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_copysignf
  sa: SDL_fabs

  </details>

  **C implementation:** [SDL_stdlib.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-137)

  Source: [SDL_stdinc.h:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4807) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622) · [SDL_stdinc.h:4831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4831) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed9461aaa7f3b238).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_copysign](https://wiki.libsdl.org/SDL3/SDL_copysign) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L37813)

  Copy the sign of one floating-point value to another.

  **Result:** the floating point value with the sign of y and the magnitude of
  x.

  **Call shape [`SDL_copysignf`](../../docs/core_catalog/bindings/math.lm2#L37813):**

  ```lm2
  math\sdl\copysignf(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of copysign is that ``copysign(x, y) = abs(x) * sign(y)``.

  Domain: `-INF <= x <= INF`, ``-INF <= y <= f``

  Range: `-INF <= z <= INF`

  This function operates on single-precision floating point values, use
  SDL_copysign for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_copysign
  sa: SDL_fabsf

  </details>

  **C implementation:** [SDL_stdlib.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-148)

  Source: [SDL_stdinc.h:4833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4833) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804) · [SDL_stdinc.h:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4857) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1034248652ff335d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_copysignf](https://wiki.libsdl.org/SDL3/SDL_copysignf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L37600)

  Return whether the value is infinity.

  **Result:** non-zero if the value is infinity, 0 otherwise.

  **Call shape [`SDL_isinf`](../../docs/core_catalog/bindings/math.lm2#L37600):**

  ```lm2
  math\sdl\isinf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isinff

  </details>

  **C implementation:** [SDL_stdlib.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-269)

  Source: [SDL_stdinc.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5195) · [LMX adapter: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37593) · [SDL_stdinc.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5207) · [LMX adapter: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afb5d42bf1013bce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isinf](https://wiki.libsdl.org/SDL3/SDL_isinf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L37782)

  Return whether the value is infinity.

  **Result:** non-zero if the value is infinity, 0 otherwise.

  **Call shape [`SDL_isinff`](../../docs/core_catalog/bindings/math.lm2#L37782):**

  ```lm2
  math\sdl\isinff(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isinf

  </details>

  **C implementation:** [SDL_stdlib.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-278)

  Source: [SDL_stdinc.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5209) · [LMX adapter: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37775) · [SDL_stdinc.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5221) · [LMX adapter: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac31f8a0580bfdb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isinff](https://wiki.libsdl.org/SDL3/SDL_isinff) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L37607)

  Return whether the value is NaN.

  **Result:** non-zero if the value is NaN, 0 otherwise.

  **Call shape [`SDL_isnan`](../../docs/core_catalog/bindings/math.lm2#L37607):**

  ```lm2
  math\sdl\isnan(input_x)
  ```

  <a id="worked-capi_44585ec9065a82ba"></a>
  **LMX example · `SDL_isnan`**

  A sample of zero can be a valid reading. Check whether it is NaN.

  ```lm2
  MissingSample:
      return: int
      run:
          double: sample := 0.0
          return: math\sdl\isnan(sample)
  ```

  The function returns 0. The sample can be included in the calculation.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isnanf

  </details>

  **C implementation:** [SDL_stdlib.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-289)

  Source: [SDL_stdinc.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5223) · [LMX adapter: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37593) · [SDL_stdinc.h:5235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5235) · [LMX adapter: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44585ec9065a82ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isnan](https://wiki.libsdl.org/SDL3/SDL_isnan) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L37789)

  Return whether the value is NaN.

  **Result:** non-zero if the value is NaN, 0 otherwise.

  **Call shape [`SDL_isnanf`](../../docs/core_catalog/bindings/math.lm2#L37789):**

  ```lm2
  math\sdl\isnanf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isnan

  </details>

  **C implementation:** [SDL_stdlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-298)

  Source: [SDL_stdinc.h:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5237) · [LMX adapter: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37775) · [SDL_stdinc.h:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5249) · [LMX adapter: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_436f4a655c5e9282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isnanf](https://wiki.libsdl.org/SDL3/SDL_isnanf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L492)

  **Call shape [`lmx_cephes_isfinite`](../../docs/core_catalog/bindings/math.lm2#L492):**

  ```lm2
  math\cephes\isfinite(input_x)
  ```

  <a id="worked-capi_df723c3806466f09"></a>
  **LMX example · `lmx_cephes_isfinite`**

  Check a sensor reading of 23.5 before taking an average.

  ```lm2
  ValidReading:
      return: int
      run:
          double: reading := 23.5
          return: math\cephes\isfinite(reading)
  ```

  A nonzero result says the reading is finite.

  **C implementation:** [isnan.c:188 (isfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-188)

  Source: [lmx_cephes.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-91) · [LMX adapter: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_df723c3806466f09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L497)

  **Call shape [`lmx_cephes_isnan`](../../docs/core_catalog/bindings/math.lm2#L497):**

  ```lm2
  math\cephes\isnan(input_x)
  ```

  **C implementation:** [isnan.c:119 (isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-119)

  Source: [lmx_cephes.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-92) · [LMX adapter: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fb1d2f31c3d08586).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L502)

  **Call shape [`lmx_cephes_signbit`](../../docs/core_catalog/bindings/math.lm2#L502):**

  ```lm2
  math\cephes\signbit(input_x)
  ```

  **C implementation:** [isnan.c:78 (signbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-78)

  Source: [lmx_cephes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-129) · [LMX adapter: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_48b8519ef3f82eda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-arithmetic"></a>
## Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `x`, `value` | Value for absolute value; the dividend in `fmod`, or the number split into integer and fractional parts in `modf`. |
| `y` | Divisor in `fmod`. In `modf`, destination for the integer part; the fractional part is returned by value. |
| `a`, `b` | Integer dividend `a` and divisor `b`; `div` forms return quotient and remainder. |
| `aa`, `bb`, `xx`, `yy0` | `aa` and `bb` are positive beta-distribution parameters; `xx` is the [0, 1] evaluation point for `incbet`, and `yy0` the [0, 1] probability for inverse `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L37855)

  Compute the absolute value of `x`.

  **Result:** the absolute value of x.

  **Call shape [`SDL_abs`](../../docs/core_catalog/bindings/math.lm2#L37855):**

  ```lm2
  math\sdl\abs(input_x)
  ```

  <a id="worked-capi_5fb4d4a0b7cbe300"></a>
  **LMX example · `SDL_abs`**

  A lift descended seven floors. Find the distance in floors regardless of direction.

  ```lm2
  FloorDistance:
      return: int
      run:
          int: difference := -7
          return: math\sdl\abs(difference)
  ```

  The distance is seven floors.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-502)

  Source: [SDL_stdinc.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2111) · [LMX adapter: math.lm2:37848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37848) · [SDL_stdinc.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2121) · [LMX adapter: math.lm2:37848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37848)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fb4d4a0b7cbe300).

  **Further reading:** [DevDocs: abs (related C operation)](https://devdocs.io/c/numeric/math/abs) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_abs](https://wiki.libsdl.org/SDL3/SDL_abs) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L37533)

  Compute the absolute value of `x`

  **Result:** the absolute value of `x`.

  **Call shape [`SDL_fabs`](../../docs/core_catalog/bindings/math.lm2#L37533):**

  ```lm2
  math\sdl\fabs(input_x)
  ```

  <a id="worked-capi_e6199f465e4bc162"></a>
  **LMX example · `SDL_fabs`**

  A point lies 2.75 m to the left of the origin.

  ```lm2
  DistanceFromZero:
      return: double
      run:
          double: coordinate := -2.75
          return: math\sdl\fabs(coordinate)
  ```

  Its distance from the origin is 2.75 m.

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `0 <= y <= INF`

  This function operates on double-precision floating point values, use
  SDL_fabsf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_fabsf

  </details>

  **C implementation:** [SDL_stdlib.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-193)

  Source: [SDL_stdinc.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4979) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4998) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6199f465e4bc162).

  **Further reading:** [DevDocs: fabs (related C operation)](https://devdocs.io/c/numeric/math/fabs) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_fabs](https://wiki.libsdl.org/SDL3/SDL_fabs) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L37715)

  Compute the absolute value of `x`

  **Result:** the absolute value of `x`.

  **Call shape [`SDL_fabsf`](../../docs/core_catalog/bindings/math.lm2#L37715):**

  ```lm2
  math\sdl\fabsf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `0 <= y <= INF`

  This function operates on single-precision floating point values, use
  SDL_fabs for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_fabs

  </details>

  **C implementation:** [SDL_stdlib.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-202)

  Source: [SDL_stdinc.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5000) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5019) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db8f72160ab1d118).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_fabsf](https://wiki.libsdl.org/SDL3/SDL_fabsf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L37639)

  Return the floating-point remainder of `x / y`

  **Result:** the remainder of `x / y`.

  **Call shape [`SDL_fmod`](../../docs/core_catalog/bindings/math.lm2#L37639):**

  ```lm2
  math\sdl\fmod(input_x input_y)
  ```

  <a id="worked-capi_611bc1b2246ea11b"></a>
  **LMX example · `SDL_fmod`**

  A total of 53.5 hours has elapsed since midnight. Find the time of day.

  ```lm2
  ClockHours:
      return: double
      run:
          double: elapsed := 53.5
          double: period := 24.0
          return: math\sdl\fmod(elapsed period)
  ```

  Two full days leave 5.5 hours, or half past five in the morning.

  <details>
  <summary>Details from the library documentation</summary>

  Divides `x` by `y`, and returns the remainder.

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`, `y != 0`

  Range: `-y <= z <= y`

  This function operates on double-precision floating point values, use
  SDL_fmodf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_fmodf
  sa: SDL_modf
  sa: SDL_trunc
  sa: SDL_ceil
  sa: SDL_floor
  sa: SDL_round
  sa: SDL_lround

  </details>

  **C implementation:** [SDL_stdlib.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-251)

  Source: [SDL_stdinc.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5135) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622) · [SDL_stdinc.h:5163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5163) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_611bc1b2246ea11b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_fmod](https://wiki.libsdl.org/SDL3/SDL_fmod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L37821)

  Return the floating-point remainder of `x / y`

  **Result:** the remainder of `x / y`.

  **Call shape [`SDL_fmodf`](../../docs/core_catalog/bindings/math.lm2#L37821):**

  ```lm2
  math\sdl\fmodf(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Divides `x` by `y`, and returns the remainder.

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`, `y != 0`

  Range: `-y <= z <= y`

  This function operates on single-precision floating point values, use
  SDL_fmod for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_fmod
  sa: SDL_truncf
  sa: SDL_modff
  sa: SDL_ceilf
  sa: SDL_floorf
  sa: SDL_roundf
  sa: SDL_lroundf

  </details>

  **C implementation:** [SDL_stdlib.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-260)

  Source: [SDL_stdinc.h:5165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5165) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804) · [SDL_stdinc.h:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5193) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_967f83e3c689939f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_fmodf](https://wiki.libsdl.org/SDL3/SDL_fmodf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L37883)

  Split `x` into integer and fractional parts

  **Result:** the fractional part of `x`.

  **Call shape [`SDL_modf`](../../docs/core_catalog/bindings/math.lm2#L37883):**

  ```lm2
  math\sdl\modf(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function operates on double-precision floating point values, use
  SDL_modff for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_modff
  sa: SDL_trunc
  sa: SDL_fmod

  </details>

  **C implementation:** [SDL_stdlib.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-345)

  Source: [SDL_stdinc.h:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5370) · [LMX adapter: math.lm2:37874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37874) · [SDL_stdinc.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5388) · [LMX adapter: math.lm2:37874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e8bcaf8eb46d4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_modf](https://wiki.libsdl.org/SDL3/SDL_modf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L37911)

  Split `x` into integer and fractional parts

  **Result:** the fractional part of `x`.

  **Call shape [`SDL_modff`](../../docs/core_catalog/bindings/math.lm2#L37911):**

  ```lm2
  math\sdl\modff(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function operates on single-precision floating point values, use
  SDL_modf for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_modf
  sa: SDL_truncf
  sa: SDL_fmodf

  </details>

  **C implementation:** [SDL_stdlib.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-354)

  Source: [SDL_stdinc.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5390) · [LMX adapter: math.lm2:37902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37902) · [SDL_stdinc.h:5408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5408) · [LMX adapter: math.lm2:37902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37902)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_261d3eec35aceebd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_modff](https://wiki.libsdl.org/SDL3/SDL_modff) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L343)

  **Call shape [`lmx_cephes_fabs`](../../docs/core_catalog/bindings/math.lm2#L343):**

  ```lm2
  math\cephes\fabs(input_x)
  ```

  **C implementation:** [fabs.c:32 (fabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffabs.c&lang=en#line-32)

  Source: [lmx_cephes.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-69) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2603c5b1ed9f2fc2).

  **Further reading:** [DevDocs: fabs (related C operation)](https://devdocs.io/c/numeric/math/fabs) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L59)

  **Call shape [`lmx_cephes_incbet`](../../docs/core_catalog/bindings/math.lm2#L59):**

  ```lm2
  math\cephes\incbet(input_aa input_bb input_xx)
  ```

  **C implementation:** [incbet.c:90 (incbet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbet.c&lang=en#line-90)

  Source: [lmx_cephes.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-89) · [LMX adapter: math.lm2:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-50) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_be93f7badc87f7dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L72)

  **Call shape [`lmx_cephes_incbi`](../../docs/core_catalog/bindings/math.lm2#L72):**

  ```lm2
  math\cephes\incbi(input_aa input_bb input_yy0)
  ```

  **C implementation:** [incbi.c:62 (incbi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbi.c&lang=en#line-62)

  Source: [lmx_cephes.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-90) · [LMX adapter: math.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-63) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_58112c544d8114ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1343)

  **LMX example:**

  ```lm2
  math\ea_libc\lmx_ea_abs(-17)
  ```

  Expected result — `17`.

  **Call shape [`lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1343):**

  ```lm2
  math\ea_libc\lmx_ea_abs(input_value)
  ```

  **C implementation:** [abs.c:32 (abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fabs.c&lang=en#line-32)

  Source: [lmx_ea_libc.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-64) · [LMX adapter: math.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_611d815c6d5a9e84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1334)

  **Call shape [`lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1334):**

  ```lm2
  math\ea_libc\lmx_ea_div(input_a input_b)
  ```

  **C implementation:** [div.c:35 (div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fdiv.c&lang=en#line-35)

  Source: [lmx_ea_libc.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-68) · [LMX adapter: math.lm2:1327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7a9c6b5ec7388ce2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1302)

  **Call shape [`lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1302):**

  ```lm2
  math\ea_libc\lmx_ea_fabs(input_value)
  ```

  **C implementation:** [fabs.c:4 (fabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabs.c&lang=en#line-4)

  Source: [lmx_ea_libc.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-81) · [LMX adapter: math.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1297)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_81358cc9833f4734).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1312)

  **Call shape [`lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1312):**

  ```lm2
  math\ea_libc\lmx_ea_fabsf(input_value)
  ```

  **C implementation:** [fabsf.c:4 (fabsf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabsf.c&lang=en#line-4)

  Source: [lmx_ea_libc.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-80) · [LMX adapter: math.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1307)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_deabe52783243778).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1369)

  **Call shape [`lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1369):**

  ```lm2
  math\ea_libc\lmx_ea_imaxabs(input_value)
  ```

  **C implementation:** [imaxabs.c:29 (imaxabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxabs.c&lang=en#line-29)

  Source: [lmx_ea_libc.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-67) · [LMX adapter: math.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_d2948e57fe591eb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1360)

  **Call shape [`lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1360):**

  ```lm2
  math\ea_libc\lmx_ea_imaxdiv(input_a input_b)
  ```

  **C implementation:** [imaxdiv.c:30 (imaxdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxdiv.c&lang=en#line-30)

  Source: [lmx_ea_libc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-71) · [LMX adapter: math.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1353)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_23d06dff8a7bf394).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1390)

  **Call shape [`lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1390):**

  ```lm2
  math\ea_libc\lmx_ea_labs(input_value)
  ```

  **C implementation:** [labs.c:32 (labs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flabs.c&lang=en#line-32)

  Source: [lmx_ea_libc.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-65) · [LMX adapter: math.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1385)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b72175bf5ca4bcf3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1381)

  **Call shape [`lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1381):**

  ```lm2
  math\ea_libc\lmx_ea_ldiv(input_a input_b)
  ```

  **C implementation:** [ldiv.c:35 (ldiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fldiv.c&lang=en#line-35)

  Source: [lmx_ea_libc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-69) · [LMX adapter: math.lm2:1374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1374)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5988ffbe970a835a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1420)

  **Call shape [`lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1420):**

  ```lm2
  math\ea_libc\lmx_ea_llabs(input_value)
  ```

  **C implementation:** [llabs.c:29 (llabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fllabs.c&lang=en#line-29)

  Source: [lmx_ea_libc.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-66) · [LMX adapter: math.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1415)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_50165eb495cd789e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1411)

  **Call shape [`lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1411):**

  ```lm2
  math\ea_libc\lmx_ea_lldiv(input_a input_b)
  ```

  **C implementation:** [lldiv.c:30 (lldiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flldiv.c&lang=en#line-30)

  Source: [lmx_ea_libc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-70) · [LMX adapter: math.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1404)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_8d958d9728488890).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="example-capi_611d815c6d5a9e84"></a>
### LMX example · `lmx_ea_abs`

A point on a number line is at −17. Find its distance from the origin.

```lm2
DistanceFromOrigin:
    return: int
    run:
        int: coordinate := -17
        return: math\ea_libc\lmx_ea_abs(coordinate)
```

The absolute value is 17. A point at 17 has the same distance.

[`lmx_ea_abs`](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_611d815c6d5a9e84) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L54)

**Practical examples**

- [Remove a prefix using overlapping memory ranges](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#scenario-more_systems_ea_overlap_move)

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `value`, `x` — Integer word whose bits are counted or whose neighboring power of two is found.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L37479)

  Determine if a unsigned 32-bit value has exactly one bit set.

  **Result:** true if exactly one bit is set in `x`, false otherwise.

  **Call shape [`SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L37479):**

  ```lm2
  math\sdl\HasExactlyOneBitSet32(input_x)
  ```

  <a id="worked-capi_26e10e247ede6e87"></a>
  **LMX example · `SDL_HasExactlyOneBitSet32`**

  Record the answer from `HasExactlyOneBitSet32` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math\sdl\HasExactlyOneBitSet32(x)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If there are no bits set (`x` is zero), or more than one bit set, this
  returns false. If any one bit is exclusively set, this returns true.

  Note that this is a forced-inline function in a header, and not a public
  API function available in the SDL library (which is to say, the code is
  embedded in the calling program and the linker and dynamic loader will not
  be able to find this function inside SDL itself).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_bits.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-132) · [LMX adapter: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37472)

  Source: [SDL_bits.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-114) · [LMX adapter: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37472) · [SDL_bits.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-132) · [LMX adapter: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26e10e247ede6e87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasExactlyOneBitSet32](https://wiki.libsdl.org/SDL3/SDL_HasExactlyOneBitSet32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L37468)

  Get the index of the most significant (set) bit in a 32-bit number.

  **Result:** the index of the most significant bit, or -1 if the value is 0.

  **Call shape [`SDL_MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L37468):**

  ```lm2
  math\sdl\MostSignificantBitIndex32(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This operation can also be stated as "count leading zeroes" and "log base 2".

  Note that this is a forced-inline function in a header, and not a public
  API function available in the SDL library (which is to say, the code is
  embedded in the calling program and the linker and dynamic loader will not
  be able to find this function inside SDL itself).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_bits.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-65) · [LMX adapter: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37461)

  Source: [SDL_bits.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-48) · [LMX adapter: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37461) · [SDL_bits.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=en#line-65) · [LMX adapter: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df7ad6531c06b3bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MostSignificantBitIndex32](https://wiki.libsdl.org/SDL3/SDL_MostSignificantBitIndex32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1348)

  **Call shape [`lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1348):**

  ```lm2
  math\ea_libc\lmx_ea_fls(input_value)
  ```

  **C implementation — source variants:** [fls.c:36 (fls)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-36) · [fls.c:66 (fls)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-66)

  Source: [lmx_ea_libc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-77) · [LMX adapter: math.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_f11f474f4e7dff2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1399)

  **Call shape [`lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1399):**

  ```lm2
  math\ea_libc\lmx_ea_flsl(input_value)
  ```

  **C implementation — source variants:** [flsl.c:36 (flsl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-36) · [flsl.c:66 (flsl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-66)

  Source: [lmx_ea_libc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-78) · [LMX adapter: math.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1394)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2d108501493de904).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1429)

  **Call shape [`lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1429):**

  ```lm2
  math\ea_libc\lmx_ea_flsll(input_value)
  ```

  **C implementation — source variants:** [flsll.c:36 (flsll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-36) · [flsll.c:66 (flsll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-66)

  Source: [lmx_ea_libc.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-79) · [LMX adapter: math.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1424)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e92da7a5a91c5453).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-rounding"></a>
## Rounding and precision

Floor, ceiling, nearest rounding and truncation select different integers. The rounding direction is especially significant for negative arguments.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Number to round. |
| `n`, `pw2` | Integer power-of-two exponent in `ldexp`: result is `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L37512)

  Compute the ceiling of `x`.

  **Result:** the ceiling of `x`.

  **Call shape [`SDL_ceil`](../../docs/core_catalog/bindings/math.lm2#L37512):**

  ```lm2
  math\sdl\ceil(input_x)
  ```

  <a id="worked-capi_917272fa6c63ad0c"></a>
  **LMX example · `SDL_ceil`**

  An order fills 4.2 boxes. How many whole boxes are needed?

  ```lm2
  ParcelBoxes:
      return: double
      run:
          double: boxes := 4.2
          return: math\sdl\ceil(boxes)
  ```

  Five boxes hold the entire order.

  <details>
  <summary>Details from the library documentation</summary>

  The ceiling of `x` is the smallest integer `y` such that `y >= x`, i.e `x`
  rounded up to the nearest integer.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on double-precision floating point values, use
  SDL_ceilf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ceilf
  sa: SDL_floor
  sa: SDL_trunc
  sa: SDL_round
  sa: SDL_lround

  </details>

  **C implementation:** [SDL_stdlib.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-114)

  Source: [SDL_stdinc.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4751) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4777) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_917272fa6c63ad0c).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ceil](https://wiki.libsdl.org/SDL3/SDL_ceil) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L37694)

  Compute the ceiling of `x`.

  **Result:** the ceiling of `x`.

  **Call shape [`SDL_ceilf`](../../docs/core_catalog/bindings/math.lm2#L37694):**

  ```lm2
  math\sdl\ceilf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The ceiling of `x` is the smallest integer `y` such that `y >= x`, i.e `x`
  rounded up to the nearest integer.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on single-precision floating point values, use
  SDL_ceil for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ceil
  sa: SDL_floorf
  sa: SDL_truncf
  sa: SDL_roundf
  sa: SDL_lroundf

  </details>

  **C implementation:** [SDL_stdlib.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-128)

  Source: [SDL_stdinc.h:4779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4779) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4805) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faf8650655693c2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ceilf](https://wiki.libsdl.org/SDL3/SDL_ceilf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L37540)

  Compute the floor of `x`.

  **Result:** the floor of `x`.

  **Call shape [`SDL_floor`](../../docs/core_catalog/bindings/math.lm2#L37540):**

  ```lm2
  math\sdl\floor(input_x)
  ```

  <a id="worked-capi_b9f89a07fda81d6d"></a>
  **LMX example · `SDL_floor`**

  A trip took 3.75 hours. Count only complete hours.

  ```lm2
  FullHours:
      return: double
      run:
          double: hours := 3.75
          return: math\sdl\floor(hours)
  ```

  Three full hours elapsed.

  <details>
  <summary>Details from the library documentation</summary>

  The floor of `x` is the largest integer `y` such that `y <= x`, i.e `x`
  rounded down to the nearest integer.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on double-precision floating point values, use
  SDL_floorf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_floorf
  sa: SDL_ceil
  sa: SDL_trunc
  sa: SDL_round
  sa: SDL_lround

  </details>

  **C implementation:** [SDL_stdlib.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-211)

  Source: [SDL_stdinc.h:5021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5021) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5047) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9f89a07fda81d6d).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_floor](https://wiki.libsdl.org/SDL3/SDL_floor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L37722)

  Compute the floor of `x`.

  **Result:** the floor of `x`.

  **Call shape [`SDL_floorf`](../../docs/core_catalog/bindings/math.lm2#L37722):**

  ```lm2
  math\sdl\floorf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The floor of `x` is the largest integer `y` such that `y <= x`, i.e `x`
  rounded down to the nearest integer.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on single-precision floating point values, use
  SDL_floor for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_floor
  sa: SDL_ceilf
  sa: SDL_truncf
  sa: SDL_roundf
  sa: SDL_lroundf

  </details>

  **C implementation:** [SDL_stdlib.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-220)

  Source: [SDL_stdinc.h:5049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5049) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5075) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b112b4894c72a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_floorf](https://wiki.libsdl.org/SDL3/SDL_floorf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L37618)

  Round `x` to the nearest integer representable as a long

  **Result:** the nearest integer to `x`.

  **Call shape [`SDL_lround`](../../docs/core_catalog/bindings/math.lm2#L37618):**

  ```lm2
  math\sdl\lround(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the nearest integer. Values halfway between integers will be
  rounded away from zero.

  Domain: `-INF <= x <= INF`

  Range: `MIN_LONG <= y <= MAX_LONG`

  This function operates on double-precision floating point values, use
  SDL_lroundf for single-precision floats. To get the result as a
  floating-point type, use SDL_round.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_lroundf
  sa: SDL_round
  sa: SDL_floor
  sa: SDL_ceil
  sa: SDL_trunc

  </details>

  **C implementation:** [SDL_stdlib.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-406)

  Source: [SDL_stdinc.h:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5532) · [LMX adapter: math.lm2:37611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37611) · [SDL_stdinc.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5559) · [LMX adapter: math.lm2:37611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37611)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29c63771af579090).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_lround](https://wiki.libsdl.org/SDL3/SDL_lround) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L37800)

  Round `x` to the nearest integer representable as a long

  **Result:** the nearest integer to `x`.

  **Call shape [`SDL_lroundf`](../../docs/core_catalog/bindings/math.lm2#L37800):**

  ```lm2
  math\sdl\lroundf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the nearest integer. Values halfway between integers will be
  rounded away from zero.

  Domain: `-INF <= x <= INF`

  Range: `MIN_LONG <= y <= MAX_LONG`

  This function operates on single-precision floating point values, use
  SDL_lround for double-precision floats. To get the result as a
  floating-point type, use SDL_roundf.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_lround
  sa: SDL_roundf
  sa: SDL_floorf
  sa: SDL_ceilf
  sa: SDL_truncf

  </details>

  **C implementation:** [SDL_stdlib.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-415)

  Source: [SDL_stdinc.h:5561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5561) · [LMX adapter: math.lm2:37793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37793) · [SDL_stdinc.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5588) · [LMX adapter: math.lm2:37793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dbbb5349e84ecf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_lroundf](https://wiki.libsdl.org/SDL3/SDL_lroundf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L37561)

  Round `x` to the nearest integer.

  **Result:** the nearest integer to `x`.

  **Call shape [`SDL_round`](../../docs/core_catalog/bindings/math.lm2#L37561):**

  ```lm2
  math\sdl\round(input_x)
  ```

  <a id="worked-capi_b0647afa0df71da8"></a>
  **LMX example · `SDL_round`**

  Snap position 12.7 to the nearest integer grid point.

  ```lm2
  NearestGrid:
      return: double
      run:
          double: coordinate := 12.7
          return: math\sdl\round(coordinate)
  ```

  The nearest grid point is 13.

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the nearest integer. Values halfway between integers will be
  rounded away from zero.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on double-precision floating point values, use
  SDL_roundf for single-precision floats. To get the result as an integer
  type, use SDL_lround.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_roundf
  sa: SDL_lround
  sa: SDL_floor
  sa: SDL_ceil
  sa: SDL_trunc

  </details>

  **C implementation:** [SDL_stdlib.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-384)

  Source: [SDL_stdinc.h:5474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5474) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5501) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0647afa0df71da8).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_round](https://wiki.libsdl.org/SDL3/SDL_round) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L37743)

  Round `x` to the nearest integer.

  **Result:** the nearest integer to `x`.

  **Call shape [`SDL_roundf`](../../docs/core_catalog/bindings/math.lm2#L37743):**

  ```lm2
  math\sdl\roundf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the nearest integer. Values halfway between integers will be
  rounded away from zero.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on single-precision floating point values, use
  SDL_round for double-precision floats. To get the result as an integer
  type, use SDL_lroundf.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_round
  sa: SDL_lroundf
  sa: SDL_floorf
  sa: SDL_ceilf
  sa: SDL_truncf

  </details>

  **C implementation:** [SDL_stdlib.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-397)

  Source: [SDL_stdinc.h:5503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5503) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5530) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8fcd70bc14a5757).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_roundf](https://wiki.libsdl.org/SDL3/SDL_roundf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L37869)

  Scale `x` by an integer power of two.

  **Result:** `x * 2^n`.

  **Call shape [`SDL_scalbn`](../../docs/core_catalog/bindings/math.lm2#L37869):**

  ```lm2
  math\sdl\scalbn(input_x input_n)
  ```

  <a id="worked-capi_93f288959ec9b25e"></a>
  **LMX example · `SDL_scalbn`**

  Reduce a 640-pixel width by a factor of four using a binary exponent of −2.

  ```lm2
  SmallerImage:
      return: double
      run:
          double: width := 640.0
          int: exponent := -2
          return: math\sdl\scalbn(width exponent)
  ```

  The new width is 160 pixels.

  <details>
  <summary>Details from the library documentation</summary>

  Multiplies `x` by the `n`th power of the floating point radix (always 2).

  Domain: `-INF <= x <= INF`, `n` integer

  Range: `-INF <= y <= INF`

  This function operates on double-precision floating point values, use
  SDL_scalbnf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_scalbnf
  sa: SDL_pow

  </details>

  **C implementation:** [SDL_stdlib.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-424)

  Source: [SDL_stdinc.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5590) · [LMX adapter: math.lm2:37860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37860) · [SDL_stdinc.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5613) · [LMX adapter: math.lm2:37860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93f288959ec9b25e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_scalbn](https://wiki.libsdl.org/SDL3/SDL_scalbn) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L37897)

  Scale `x` by an integer power of two.

  **Result:** `x * 2^n`.

  **Call shape [`SDL_scalbnf`](../../docs/core_catalog/bindings/math.lm2#L37897):**

  ```lm2
  math\sdl\scalbnf(input_x input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Multiplies `x` by the `n`th power of the floating point radix (always 2).

  Domain: `-INF <= x <= INF`, `n` integer

  Range: `-INF <= y <= INF`

  This function operates on single-precision floating point values, use
  SDL_scalbn for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_scalbn
  sa: SDL_powf

  </details>

  **C implementation:** [SDL_stdlib.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-439)

  Source: [SDL_stdinc.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5615) · [LMX adapter: math.lm2:37888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37888) · [SDL_stdinc.h:5638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5638) · [LMX adapter: math.lm2:37888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37888)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d49cf4bb74b9998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_scalbnf](https://wiki.libsdl.org/SDL3/SDL_scalbnf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L37589)

  Truncate `x` to an integer.

  **Result:** `x` truncated to an integer.

  **Call shape [`SDL_trunc`](../../docs/core_catalog/bindings/math.lm2#L37589):**

  ```lm2
  math\sdl\trunc(input_x)
  ```

  <a id="worked-capi_eddaa15f2df2010e"></a>
  **LMX example · `SDL_trunc`**

  An object moved 3.8 units to the left. Keep the whole part of the signed displacement.

  ```lm2
  WholeDisplacement:
      return: double
      run:
          double: displacement := -3.8
          return: math\sdl\trunc(displacement)
  ```

  Discarding the fractional part gives −3.

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the next closest integer to 0. This is equivalent to removing
  the fractional part of `x`, leaving only the integer part.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on double-precision floating point values, use
  SDL_truncf for single-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_truncf
  sa: SDL_fmod
  sa: SDL_ceil
  sa: SDL_floor
  sa: SDL_round
  sa: SDL_lround

  </details>

  **C implementation:** [SDL_stdlib.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-229)

  Source: [SDL_stdinc.h:5077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5077) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5104) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eddaa15f2df2010e).

  **Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_trunc](https://wiki.libsdl.org/SDL3/SDL_trunc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L37771)

  Truncate `x` to an integer.

  **Result:** `x` truncated to an integer.

  **Call shape [`SDL_truncf`](../../docs/core_catalog/bindings/math.lm2#L37771):**

  ```lm2
  math\sdl\truncf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rounds `x` to the next closest integer to 0. This is equivalent to removing
  the fractional part of `x`, leaving only the integer part.

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`, y integer

  This function operates on single-precision floating point values, use
  SDL_trunc for double-precision floats.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_trunc
  sa: SDL_fmodf
  sa: SDL_ceilf
  sa: SDL_floorf
  sa: SDL_roundf
  sa: SDL_lroundf

  </details>

  **C implementation:** [SDL_stdlib.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-242)

  Source: [SDL_stdinc.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5106) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5133) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3da1f4c6885b59d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_truncf](https://wiki.libsdl.org/SDL3/SDL_truncf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L283)

  **Call shape [`lmx_cephes_ceil`](../../docs/core_catalog/bindings/math.lm2#L283):**

  ```lm2
  math\cephes\ceil(input_x)
  ```

  **C implementation:** [floor.c:109 (ceil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-109)

  Source: [lmx_cephes.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-38) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_33f193c05b17ea37).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L348)

  **Call shape [`lmx_cephes_floor`](../../docs/core_catalog/bindings/math.lm2#L348):**

  ```lm2
  math\cephes\floor(input_x)
  ```

  **C implementation:** [floor.c:166 (floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-166)

  Source: [lmx_cephes.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-73) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4865d2fab3cdfd57).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L721)

  **Call shape [`lmx_cephes_frexp`](../../docs/core_catalog/bindings/math.lm2#L721):**

  ```lm2
  math\cephes\frexp(input_x input_pw2)
  ```

  **C implementation:** [floor.c:252 (frexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-252)

  Source: [lmx_cephes.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-74) · [LMX adapter: math.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-713) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_0fe0ddce9b8a55e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L645)

  **Call shape [`lmx_cephes_ldexp`](../../docs/core_catalog/bindings/math.lm2#L645):**

  ```lm2
  math\cephes\ldexp(input_x input_pw2)
  ```

  <a id="worked-capi_5a478906bb005183"></a>
  **LMX example · `lmx_cephes_ldexp`**

  Scale 0.75 by a factor of 16 using a binary exponent of 4.

  ```lm2
  EnlargeFraction:
      return: double
      run:
          double: fraction := 0.75
          int: shift := 4
          return: math\cephes\ldexp(fraction shift)
  ```

  The result is 12.

  **C implementation:** [floor.c:359 (ldexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-359)

  Source: [lmx_cephes.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-106) · [LMX adapter: math.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-637) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_5a478906bb005183).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L438)

  **Call shape [`lmx_cephes_round`](../../docs/core_catalog/bindings/math.lm2#L438):**

  ```lm2
  math\cephes\round(input_x)
  ```

  **C implementation:** [round.c:42 (round)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fround.c&lang=en#line-42)

  Source: [lmx_cephes.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-128) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3290dcc3350c1ec6).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `xx` | Function argument. `sin`/`cos`/`tan`/`cot` accept radians, `*dg` forms accept degrees; inverse trigonometric functions return radians. |
| `y` | The y coordinate in `atan2(y, x)`, or the second leg length in `hypot(x, y)`. |
| `d`, `m`, `s` | Degrees, arcminutes and arcseconds converted to radians by `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L37491)

  Compute the arc cosine of `x`.

  **Result:** arc cosine of `x`, in radians.

  **Call shape [`SDL_acos`](../../docs/core_catalog/bindings/math.lm2#L37491):**

  ```lm2
  math\sdl\acos(input_x)
  ```

  <a id="worked-capi_ee6b6391b1d342b7"></a>
  **LMX example · `SDL_acos`**

  The cosine of the angle between two directions is zero. Recover the angle.

  ```lm2
  RightAngle:
      return: double
      run:
          double: cosine := 0.0
          return: math\sdl\acos(cosine)
  ```

  The result is π/2 radians. The directions are perpendicular.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = acos(x)` is `x = cos(y)`.

  Domain: `-1 <= x <= 1`

  Range: `0 <= y <= Pi`

  This function operates on double-precision floating point values, use
  SDL_acosf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_acosf
  sa: SDL_asin
  sa: SDL_cos

  </details>

  **C implementation:** [SDL_stdlib.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-63)

  Source: [SDL_stdinc.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4495) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4523) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee6b6391b1d342b7).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_acos](https://wiki.libsdl.org/SDL3/SDL_acos) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L37673)

  Compute the arc cosine of `x`.

  **Result:** arc cosine of `x`, in radians.

  **Call shape [`SDL_acosf`](../../docs/core_catalog/bindings/math.lm2#L37673):**

  ```lm2
  math\sdl\acosf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = acos(x)` is `x = cos(y)`.

  Domain: `-1 <= x <= 1`

  Range: `0 <= y <= Pi`

  This function operates on single-precision floating point values, use
  SDL_acos for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_acos
  sa: SDL_asinf
  sa: SDL_cosf

  </details>

  **C implementation:** [SDL_stdlib.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-81)

  Source: [SDL_stdinc.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4525) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4553) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17363e900b48ad1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_acosf](https://wiki.libsdl.org/SDL3/SDL_acosf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L37498)

  Compute the arc sine of `x`.

  **Result:** arc sine of `x`, in radians.

  **Call shape [`SDL_asin`](../../docs/core_catalog/bindings/math.lm2#L37498):**

  ```lm2
  math\sdl\asin(input_x)
  ```

  <a id="worked-capi_ff02207003697789"></a>
  **LMX example · `SDL_asin`**

  The height of a point is half its straight-line distance from the observer. Find the elevation angle.

  ```lm2
  ElevationAngle:
      return: double
      run:
          double: ratio := 0.5
          return: math\sdl\asin(ratio)
  ```

  The angle is π/6 radians, or 30°.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = asin(x)` is `x = sin(y)`.

  Domain: `-1 <= x <= 1`

  Range: `-Pi/2 <= y <= Pi/2`

  This function operates on double-precision floating point values, use
  SDL_asinf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_asinf
  sa: SDL_acos
  sa: SDL_sin

  </details>

  **C implementation:** [SDL_stdlib.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-90)

  Source: [SDL_stdinc.h:4555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4555) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4583) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff02207003697789).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_asin](https://wiki.libsdl.org/SDL3/SDL_asin) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L37680)

  Compute the arc sine of `x`.

  **Result:** arc sine of `x`, in radians.

  **Call shape [`SDL_asinf`](../../docs/core_catalog/bindings/math.lm2#L37680):**

  ```lm2
  math\sdl\asinf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = asin(x)` is `x = sin(y)`.

  Domain: `-1 <= x <= 1`

  Range: `-Pi/2 <= y <= Pi/2`

  This function operates on single-precision floating point values, use
  SDL_asin for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_asin
  sa: SDL_acosf
  sa: SDL_sinf

  </details>

  **C implementation:** [SDL_stdlib.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-105)

  Source: [SDL_stdinc.h:4585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4585) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4613) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e628fb9435d7ed95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_asinf](https://wiki.libsdl.org/SDL3/SDL_asinf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L37505)

  Compute the arc tangent of `x`.

  **Result:** arc tangent of of `x` in radians, or 0 if `x = 0`.

  **Call shape [`SDL_atan`](../../docs/core_catalog/bindings/math.lm2#L37505):**

  ```lm2
  math\sdl\atan(input_x)
  ```

  <a id="worked-capi_8373998da5266bba"></a>
  **LMX example · `SDL_atan`**

  A road rises one metre per horizontal metre. Find its incline.

  ```lm2
  Incline:
      return: double
      run:
          double: gradient := 1.0
          return: math\sdl\atan(gradient)
  ```

  The incline is π/4 radians, or 45°.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = atan(x)` is `x = tan(y)`.

  Domain: `-INF <= x <= INF`

  Range: `-Pi/2 <= y <= Pi/2`

  This function operates on double-precision floating point values, use
  SDL_atanf for single-precision floats.

  To calculate the arc tangent of y / x, use SDL_atan2.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  This file contains portable stdlib functions for SDL

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atanf
  sa: SDL_atan2
  sa: SDL_tan

  </details>

  **C implementation:** [SDL_stdlib.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-27)

  Source: [SDL_stdlib.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-23) · [SDL_stdinc.h:4615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4615) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8373998da5266bba).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atan](https://wiki.libsdl.org/SDL3/SDL_atan) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L37661)

  Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.

  **Result:** arc tangent of of `y / x` in radians, or, if `x = 0`, either
  `-Pi/2`, `0`, or `Pi/2`, depending on the value of `y`.

  **Call shape [`SDL_atan2`](../../docs/core_catalog/bindings/math.lm2#L37661):**

  ```lm2
  math\sdl\atan2(input_y input_x)
  ```

  <a id="worked-capi_7c1b6e066586510d"></a>
  **LMX example · `SDL_atan2`**

  A vector points one unit up and one unit right. Pass the vertical component first.

  ```lm2
  DirectionAngle:
      return: double
      run:
          double: vertical := 1.0
          double: horizontal := 1.0
          return: math\sdl\atan2(vertical horizontal)
  ```

  Its angle above the horizontal is π/4, about 0.7854 radians.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `z = atan2(x, y)` is `y = x tan(z)`, where the quadrant
  of z is determined based on the signs of x and y.

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`

  Range: `-Pi <= y <= Pi`

  This function operates on double-precision floating point values, use
  SDL_atan2f for single-precision floats.

  To calculate the arc tangent of a single value, use SDL_atan.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atan2f
  sa: SDL_atan
  sa: SDL_tan

  </details>

  **C implementation:** [SDL_stdlib.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-45)

  Source: [SDL_stdinc.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4679) · [LMX adapter: math.lm2:37651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37651) · [SDL_stdinc.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4713) · [LMX adapter: math.lm2:37651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37651)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c1b6e066586510d).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atan2](https://wiki.libsdl.org/SDL3/SDL_atan2) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L37843)

  Compute the arc tangent of `y / x`, using the signs of x and y to adjust the result's quadrant.

  **Result:** arc tangent of of `y / x` in radians, or, if `x = 0`, either
  `-Pi/2`, `0`, or `Pi/2`, depending on the value of `y`.

  **Call shape [`SDL_atan2f`](../../docs/core_catalog/bindings/math.lm2#L37843):**

  ```lm2
  math\sdl\atan2f(input_y input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `z = atan2(x, y)` is `y = x tan(z)`, where the quadrant
  of z is determined based on the signs of x and y.

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`

  Range: `-Pi <= y <= Pi`

  This function operates on single-precision floating point values, use
  SDL_atan2 for double-precision floats.

  To calculate the arc tangent of a single value, use SDL_atanf.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atan2
  sa: SDL_atan
  sa: SDL_tan

  </details>

  **C implementation:** [SDL_stdlib.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-54)

  Source: [SDL_stdinc.h:4715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4715) · [LMX adapter: math.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37833) · [SDL_stdinc.h:4749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4749) · [LMX adapter: math.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9df00d4294977000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atan2f](https://wiki.libsdl.org/SDL3/SDL_atan2f) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L37687)

  Compute the arc tangent of `x`.

  **Result:** arc tangent of of `x` in radians, or 0 if `x = 0`.

  **Call shape [`SDL_atanf`](../../docs/core_catalog/bindings/math.lm2#L37687):**

  ```lm2
  math\sdl\atanf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = atan(x)` is `x = tan(y)`.

  Domain: `-INF <= x <= INF`

  Range: `-Pi/2 <= y <= Pi/2`

  This function operates on single-precision floating point values, use
  SDL_atan for dboule-precision floats.

  To calculate the arc tangent of y / x, use SDL_atan2f.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atan
  sa: SDL_atan2f
  sa: SDL_tanf

  </details>

  **C implementation:** [SDL_stdlib.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-36)

  Source: [SDL_stdinc.h:4647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4647) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4677) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d7cca72ee289d82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atanf](https://wiki.libsdl.org/SDL3/SDL_atanf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L37519)

  Compute the cosine of `x`.

  **Result:** cosine of `x`.

  **Call shape [`SDL_cos`](../../docs/core_catalog/bindings/math.lm2#L37519):**

  ```lm2
  math\sdl\cos(input_x)
  ```

  <a id="worked-capi_05ceb9666eb3abe4"></a>
  **LMX example · `SDL_cos`**

  Project an eight-metre ray inclined at 60° onto the horizontal axis. Supply the angle in radians.

  ```lm2
  double: angle := 1.0471975512
  double: metres := 8.0 * math\sdl\cos(angle)
  ```

  The cosine is 0.5, so the projection is four metres.

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-1 <= y <= 1`

  This function operates on double-precision floating point values, use
  SDL_cosf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_cosf
  sa: SDL_acos
  sa: SDL_sin

  </details>

  **C implementation:** [SDL_stdlib.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-157)

  Source: [SDL_stdinc.h:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4859) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4885) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05ceb9666eb3abe4).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_cos](https://wiki.libsdl.org/SDL3/SDL_cos) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L37701)

  Compute the cosine of `x`.

  **Result:** cosine of `x`.

  **Call shape [`SDL_cosf`](../../docs/core_catalog/bindings/math.lm2#L37701):**

  ```lm2
  math\sdl\cosf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-1 <= y <= 1`

  This function operates on single-precision floating point values, use
  SDL_cos for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_cos
  sa: SDL_acosf
  sa: SDL_sinf

  </details>

  **C implementation:** [SDL_stdlib.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-166)

  Source: [SDL_stdinc.h:4887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4887) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4913) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fe87ea73a1263b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_cosf](https://wiki.libsdl.org/SDL3/SDL_cosf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L37568)

  Compute the sine of `x`.

  **Result:** sine of `x`.

  **Call shape [`SDL_sin`](../../docs/core_catalog/bindings/math.lm2#L37568):**

  ```lm2
  math\sdl\sin(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-1 <= y <= 1`

  This function operates on double-precision floating point values, use
  SDL_sinf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_sinf
  sa: SDL_asin
  sa: SDL_cos

  </details>

  **C implementation:** [SDL_stdlib.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-448)

  Source: [SDL_stdinc.h:5640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5640) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5666) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b173df46fb211d1f).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_sin](https://wiki.libsdl.org/SDL3/SDL_sin) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L37750)

  Compute the sine of `x`.

  **Result:** sine of `x`.

  **Call shape [`SDL_sinf`](../../docs/core_catalog/bindings/math.lm2#L37750):**

  ```lm2
  math\sdl\sinf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-1 <= y <= 1`

  This function operates on single-precision floating point values, use
  SDL_sin for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_sin
  sa: SDL_asinf
  sa: SDL_cosf

  </details>

  **C implementation:** [SDL_stdlib.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-457)

  Source: [SDL_stdinc.h:5668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5668) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5694) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7b4214873e771f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_sinf](https://wiki.libsdl.org/SDL3/SDL_sinf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L37582)

  Compute the tangent of `x`.

  **Result:** tangent of `x`.

  **Call shape [`SDL_tan`](../../docs/core_catalog/bindings/math.lm2#L37582):**

  ```lm2
  math\sdl\tan(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`

  This function operates on double-precision floating point values, use
  SDL_tanf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_tanf
  sa: SDL_sin
  sa: SDL_cos
  sa: SDL_atan
  sa: SDL_atan2

  </details>

  **C implementation:** [SDL_stdlib.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-484)

  Source: [SDL_stdinc.h:5748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5748) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5776) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_256735740e1c4b47).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_tan](https://wiki.libsdl.org/SDL3/SDL_tan) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L37764)

  Compute the tangent of `x`.

  **Result:** tangent of `x`.

  **Call shape [`SDL_tanf`](../../docs/core_catalog/bindings/math.lm2#L37764):**

  ```lm2
  math\sdl\tanf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`

  Range: `-INF <= y <= INF`

  This function operates on single-precision floating point values, use
  SDL_tan for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_tan
  sa: SDL_sinf
  sa: SDL_cosf
  sa: SDL_atanf
  sa: SDL_atan2f

  </details>

  **C implementation:** [SDL_stdlib.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-493)

  Source: [SDL_stdinc.h:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5778) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5806) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c20da37238de5b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_tanf](https://wiki.libsdl.org/SDL3/SDL_tanf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L253)

  **Call shape [`lmx_cephes_acos`](../../docs/core_catalog/bindings/math.lm2#L253):**

  ```lm2
  math\cephes\acos(input_x)
  ```

  **C implementation:** [asin.c:306 (acos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=en#line-306)

  Source: [lmx_cephes.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-12) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_d0f76abc823ccaa5).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L258)

  **Call shape [`lmx_cephes_acosh`](../../docs/core_catalog/bindings/math.lm2#L258):**

  ```lm2
  math\cephes\acosh(input_x)
  ```

  **C implementation:** [acosh.c:137 (acosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Facosh.c&lang=en#line-137)

  Source: [lmx_cephes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-13) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_35a9f3429093c77c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L263)

  **Call shape [`lmx_cephes_asin`](../../docs/core_catalog/bindings/math.lm2#L263):**

  ```lm2
  math\cephes\asin(input_x)
  ```

  **C implementation:** [asin.c:255 (asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=en#line-255)

  Source: [lmx_cephes.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-15) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_23f162730a07fe23).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L511)

  **Call shape [`lmx_cephes_asinh`](../../docs/core_catalog/bindings/math.lm2#L511):**

  ```lm2
  math\cephes\asinh(input_xx)
  ```

  **C implementation:** [asinh.c:123 (asinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasinh.c&lang=en#line-123)

  Source: [lmx_cephes.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-16) · [LMX adapter: math.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-506) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4145cc15c4127cb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L268)

  **Call shape [`lmx_cephes_atan`](../../docs/core_catalog/bindings/math.lm2#L268):**

  ```lm2
  math\cephes\atan(input_x)
  ```

  **C implementation:** [atan.c:191 (atan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=en#line-191)

  Source: [lmx_cephes.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-17) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a40fe436376db8ab).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L557)

  **Call shape [`lmx_cephes_atan2`](../../docs/core_catalog/bindings/math.lm2#L557):**

  ```lm2
  math\cephes\atan2(input_y input_x)
  ```

  **C implementation:** [atan.c:250 (atan2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=en#line-250)

  Source: [lmx_cephes.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-18) · [LMX adapter: math.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-550) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_24adec162d878b0d).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L273)

  **Call shape [`lmx_cephes_atanh`](../../docs/core_catalog/bindings/math.lm2#L273):**

  ```lm2
  math\cephes\atanh(input_x)
  ```

  **C implementation:** [atanh.c:125 (atanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatanh.c&lang=en#line-125)

  Source: [lmx_cephes.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-19) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_978f960de1e59f21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L288)

  **Call shape [`lmx_cephes_cos`](../../docs/core_catalog/bindings/math.lm2#L288):**

  ```lm2
  math\cephes\cos(input_x)
  ```

  **C implementation:** [sin.c:297 (cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-297)

  Source: [lmx_cephes.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-48) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_103ea02e017b27e8).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L293)

  **Call shape [`lmx_cephes_cosdg`](../../docs/core_catalog/bindings/math.lm2#L293):**

  ```lm2
  math\cephes\cosdg(input_x)
  ```

  <a id="worked-capi_3b1a44b875dcf302"></a>
  **LMX example · `lmx_cephes_cosdg`**

  An 8 m cable makes an angle of 60° with the ground. Find its horizontal projection.

  ```lm2
  GroundDistance:
      return: double
      run:
          double: degrees := 60.0
          return: math\cephes\cosdg(degrees) * 8.0
  ```

  The projection is 4 m.

  **C implementation:** [sindg.c:251 (cosdg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=en#line-251)

  Source: [lmx_cephes.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-49) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3b1a44b875dcf302).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L298)

  **Call shape [`lmx_cephes_cosh`](../../docs/core_catalog/bindings/math.lm2#L298):**

  ```lm2
  math\cephes\cosh(input_x)
  ```

  **C implementation:** [cosh.c:58 (cosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcosh.c&lang=en#line-58)

  Source: [lmx_cephes.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-50) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_762e6f1f1531a4a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L303)

  **Call shape [`lmx_cephes_cosm1`](../../docs/core_catalog/bindings/math.lm2#L303):**

  ```lm2
  math\cephes\cosm1(input_x)
  ```

  **C implementation:** [unity.c:128 (cosm1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-128)

  Source: [lmx_cephes.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-51) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_800edf20ab65f556).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L308)

  **Call shape [`lmx_cephes_cot`](../../docs/core_catalog/bindings/math.lm2#L308):**

  ```lm2
  math\cephes\cot(input_x)
  ```

  **C implementation:** [tan.c:219 (cot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=en#line-219)

  Source: [lmx_cephes.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-52) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_20613088699937fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L313)

  **Call shape [`lmx_cephes_cotdg`](../../docs/core_catalog/bindings/math.lm2#L313):**

  ```lm2
  math\cephes\cotdg(input_x)
  ```

  **C implementation:** [tandg.c:171 (cotdg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=en#line-171)

  Source: [lmx_cephes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-53) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ac1e6f999e920703).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L522)

  **Call shape [`lmx_cephes_hypot`](../../docs/core_catalog/bindings/math.lm2#L522):**

  ```lm2
  math\cephes\hypot(input_x input_y)
  ```

  <a id="worked-capi_20a89ab2d387434d"></a>
  **LMX example · `lmx_cephes_hypot`**

  Find the diagonal of a 12 cm by 5 cm screen.

  ```lm2
  ScreenDiagonal:
      return: double
      run:
          double: width := 12.0
          double: height := 5.0
          return: math\cephes\hypot(width height)
  ```

  The diagonal measures 13 cm.

  **C implementation:** [cmplx.c:453 (hypot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-453)

  Source: [lmx_cephes.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-81) · [LMX adapter: math.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_20a89ab2d387434d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L201)

  **Call shape [`lmx_cephes_radian`](../../docs/core_catalog/bindings/math.lm2#L201):**

  ```lm2
  math\cephes\radian(input_d input_m input_s)
  ```

  <a id="worked-capi_b34f901217b6203d"></a>
  **LMX example · `lmx_cephes_radian`**

  Convert a right angle from degrees, minutes and seconds to radians.

  ```lm2
  QuarterTurn:
      return: double
      run:
          double: degrees := 90.0
          double: minutes := 0.0
          double: seconds := 0.0
          return: math\cephes\radian(degrees minutes seconds)
  ```

  A quarter turn is π/2, about 1.5708 radians.

  **C implementation:** [sin.c:382 (radian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-382)

  Source: [lmx_cephes.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-127) · [LMX adapter: math.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-192) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b34f901217b6203d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L443)

  **Call shape [`lmx_cephes_sin`](../../docs/core_catalog/bindings/math.lm2#L443):**

  ```lm2
  math\cephes\sin(input_x)
  ```

  **C implementation:** [sin.c:217 (sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-217)

  Source: [lmx_cephes.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-130) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_094c01a96c8b3ba0).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L448)

  **Call shape [`lmx_cephes_sindg`](../../docs/core_catalog/bindings/math.lm2#L448):**

  ```lm2
  math\cephes\sindg(input_x)
  ```

  <a id="worked-capi_e5fb67267e74e3fb"></a>
  **LMX example · `lmx_cephes_sindg`**

  A 6 m ladder makes a 30° angle with the ground. Find the height of its top.

  ```lm2
  LadderHeight:
      return: double
      run:
          double: degrees := 30.0
          return: math\cephes\sindg(degrees) * 6.0
  ```

  The sine is 0.5, so the height is 3 m.

  **C implementation:** [sindg.c:186 (sindg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=en#line-186)

  Source: [lmx_cephes.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-131) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e5fb67267e74e3fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L453)

  **Call shape [`lmx_cephes_sinh`](../../docs/core_catalog/bindings/math.lm2#L453):**

  ```lm2
  math\cephes\sinh(input_x)
  ```

  **C implementation:** [sinh.c:111 (sinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsinh.c&lang=en#line-111)

  Source: [lmx_cephes.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-132) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e158425d03ad201f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L463)

  **Call shape [`lmx_cephes_tan`](../../docs/core_catalog/bindings/math.lm2#L463):**

  ```lm2
  math\cephes\tan(input_x)
  ```

  **C implementation:** [tan.c:199 (tan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=en#line-199)

  Source: [lmx_cephes.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-139) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3ae68267f3453f3f).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L468)

  **Call shape [`lmx_cephes_tandg`](../../docs/core_catalog/bindings/math.lm2#L468):**

  ```lm2
  math\cephes\tandg(input_x)
  ```

  <a id="worked-capi_7997c922227d0171"></a>
  **LMX example · `lmx_cephes_tandg`**

  A 45° slope spans 3 m horizontally. Find its rise.

  ```lm2
  RampRise:
      return: double
      run:
          double: degrees := 45.0
          return: math\cephes\tandg(degrees) * 3.0
  ```

  The tangent of 45° is 1, so the rise is 3 m.

  **C implementation:** [tandg.c:163 (tandg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=en#line-163)

  Source: [lmx_cephes.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-140) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7997c922227d0171).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L473)

  **Call shape [`lmx_cephes_tanh`](../../docs/core_catalog/bindings/math.lm2#L473):**

  ```lm2
  math\cephes\tanh(input_x)
  ```

  **C implementation:** [tanh.c:107 (tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftanh.c&lang=en#line-107)

  Source: [lmx_cephes.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-141) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3f7b99dcac384602).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Function argument, exponent, order or parameters: `pow(x, y)` computes `x^y`; `n`/`nn`/`v` give the Bessel order, and `a`/`b`/`c` parameterize beta, gamma and hypergeometric functions. |
| `ai`, `aip`, `bi`, `bip` | Four `airy` outputs: Ai, its derivative, Bi and its derivative. |
| `y0` | Probability for `igami`, the inverse complemented incomplete gamma function. |
| `ret`, `err` | `ret` receives overflow-checked addition/multiplication; `err` receives a hypergeometric-function error estimate. |
| `sign`, `type` | In `expx2`, negative `sign` selects `exp(−x²)`; otherwise the result is `exp(x²)`. `type` selects the convergence adjustment in `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L37526)

  Compute the exponential of `x`.

  **Result:** value of `e^x`.

  **Call shape [`SDL_exp`](../../docs/core_catalog/bindings/math.lm2#L37526):**

  ```lm2
  math\sdl\exp(input_x)
  ```

  <a id="worked-capi_1a35528d0998d0fe"></a>
  **LMX example · `SDL_exp`**

  A quantity decays exponentially. What fraction remains after one time constant?

  ```lm2
  RemainingShare:
      return: double
      run:
          double: exponent := -1.0
          return: math\sdl\exp(exponent)
  ```

  About 0.3679 of the initial value remains.

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = exp(x)` is `y = e^x`, where `e` is the base of the
  natural logarithm. The inverse is the natural logarithm, SDL_log.

  Domain: `-INF <= x <= INF`

  Range: `0 <= y <= INF`

  The output will overflow if `exp(x)` is too large to be represented.

  This function operates on double-precision floating point values, use
  SDL_expf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_expf
  sa: SDL_log

  </details>

  **C implementation:** [SDL_stdlib.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-175)

  Source: [SDL_stdinc.h:4915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4915) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:4945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4945) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a35528d0998d0fe).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_exp](https://wiki.libsdl.org/SDL3/SDL_exp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L37708)

  Compute the exponential of `x`.

  **Result:** value of `e^x`.

  **Call shape [`SDL_expf`](../../docs/core_catalog/bindings/math.lm2#L37708):**

  ```lm2
  math\sdl\expf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The definition of `y = exp(x)` is `y = e^x`, where `e` is the base of the
  natural logarithm. The inverse is the natural logarithm, SDL_logf.

  Domain: `-INF <= x <= INF`

  Range: `0 <= y <= INF`

  The output will overflow if `exp(x)` is too large to be represented.

  This function operates on single-precision floating point values, use
  SDL_exp for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_exp
  sa: SDL_logf

  </details>

  **C implementation:** [SDL_stdlib.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-184)

  Source: [SDL_stdinc.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4947) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:4977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4977) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_662b52111ee7bb69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_expf](https://wiki.libsdl.org/SDL3/SDL_expf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L37547)

  Compute the natural logarithm of `x`.

  **Result:** the natural logarithm of `x`.

  **Call shape [`SDL_log`](../../docs/core_catalog/bindings/math.lm2#L37547):**

  ```lm2
  math\sdl\log(input_x)
  ```

  <a id="worked-capi_825ccdf3542c4810"></a>
  **LMX example · `SDL_log`**

  For continuous growth at unit rate, the natural logarithm of two gives the doubling time.

  ```lm2
  DoublingInterval:
      return: double
      run:
          double: ratio := 2.0
          return: math\sdl\log(ratio)
  ```

  Doubling takes about 0.6931 time units.

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 < x <= INF`

  Range: `-INF <= y <= INF`

  It is an error for `x` to be less than or equal to 0.

  This function operates on double-precision floating point values, use
  SDL_logf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_logf
  sa: SDL_log10
  sa: SDL_exp

  </details>

  **C implementation:** [SDL_stdlib.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-309)

  Source: [SDL_stdinc.h:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5251) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5279) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_825ccdf3542c4810).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_log](https://wiki.libsdl.org/SDL3/SDL_log) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L37554)

  Compute the base-10 logarithm of `x`.

  **Result:** the logarithm of `x`.

  **Call shape [`SDL_log10`](../../docs/core_catalog/bindings/math.lm2#L37554):**

  ```lm2
  math\sdl\log10(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 < x <= INF`

  Range: `-INF <= y <= INF`

  It is an error for `x` to be less than or equal to 0.

  This function operates on double-precision floating point values, use
  SDL_log10f for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_log10f
  sa: SDL_log
  sa: SDL_pow

  </details>

  **C implementation:** [SDL_stdlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-327)

  Source: [SDL_stdinc.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5310) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5338) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb6c2e16ee969c36).

  **Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_log10](https://wiki.libsdl.org/SDL3/SDL_log10) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L37729)

  Compute the base-10 logarithm of `x`.

  **Result:** the logarithm of `x`.

  **Call shape [`SDL_log10f`](../../docs/core_catalog/bindings/math.lm2#L37729):**

  ```lm2
  math\sdl\log10f(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 < x <= INF`

  Range: `-INF <= y <= INF`

  It is an error for `x` to be less than or equal to 0.

  This function operates on single-precision floating point values, use
  SDL_log10 for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_log10
  sa: SDL_logf
  sa: SDL_powf

  </details>

  **C implementation:** [SDL_stdlib.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-336)

  Source: [SDL_stdinc.h:5340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5340) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5368) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_517d3d24100297d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_log10f](https://wiki.libsdl.org/SDL3/SDL_log10f) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L37736)

  Compute the natural logarithm of `x`.

  **Result:** the natural logarithm of `x`.

  **Call shape [`SDL_logf`](../../docs/core_catalog/bindings/math.lm2#L37736):**

  ```lm2
  math\sdl\logf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 < x <= INF`

  Range: `-INF <= y <= INF`

  It is an error for `x` to be less than or equal to 0.

  This function operates on single-precision floating point values, use
  SDL_log for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_log
  sa: SDL_expf

  </details>

  **C implementation:** [SDL_stdlib.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-318)

  Source: [SDL_stdinc.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5281) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5308) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80a7b2204e2fa6c8).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_logf](https://wiki.libsdl.org/SDL3/SDL_logf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L37647)

  Raise `x` to the power `y`

  **Result:** `x` raised to the power `y`.

  **Call shape [`SDL_pow`](../../docs/core_catalog/bindings/math.lm2#L37647):**

  ```lm2
  math\sdl\pow(input_x input_y)
  ```

  <a id="worked-capi_5c9cb8ccd0e102ae"></a>
  **LMX example · `SDL_pow`**

  A value grows by a factor of 1.5 twice.

  ```lm2
  CompoundGrowth:
      return: double
      run:
          double: factor := 1.5
          double: periods := 2.0
          return: math\sdl\pow(factor periods)
  ```

  It ends up at 2.25 times its original value.

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`

  Range: `-INF <= z <= INF`

  If `y` is the base of the natural logarithm (e), consider using SDL_exp
  instead.

  This function operates on double-precision floating point values, use
  SDL_powf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_powf
  sa: SDL_exp
  sa: SDL_log

  </details>

  **C implementation:** [SDL_stdlib.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-366)

  Source: [SDL_stdinc.h:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5410) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622) · [SDL_stdinc.h:5440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5440) · [LMX adapter: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c9cb8ccd0e102ae).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_pow](https://wiki.libsdl.org/SDL3/SDL_pow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L37829)

  Raise `x` to the power `y`

  **Result:** `x` raised to the power `y`.

  **Call shape [`SDL_powf`](../../docs/core_catalog/bindings/math.lm2#L37829):**

  ```lm2
  math\sdl\powf(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `-INF <= x <= INF`, `-INF <= y <= INF`

  Range: `-INF <= z <= INF`

  If `y` is the base of the natural logarithm (e), consider using SDL_exp
  instead.

  This function operates on single-precision floating point values, use
  SDL_pow for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_pow
  sa: SDL_expf
  sa: SDL_logf

  </details>

  **C implementation:** [SDL_stdlib.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-375)

  Source: [SDL_stdinc.h:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5442) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804) · [SDL_stdinc.h:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5472) · [LMX adapter: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb339d9740740de7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_powf](https://wiki.libsdl.org/SDL3/SDL_powf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37927)

  Add two integers, checking for overflow.

  **Result:** false on overflow, true if result is added without overflow.

  **Call shape [`SDL_size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37927):**

  ```lm2
  math\sdl\size_add_check_overflow(input_a input_b input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `a + b` would overflow, return false.

  Otherwise store `a + b` via ret and return true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_stdinc.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6134) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  Source: [SDL_stdinc.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6117) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916) · [SDL_stdinc.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6134) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e49291e35864a44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_size_add_check_overflow](https://wiki.libsdl.org/SDL3/SDL_size_add_check_overflow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37936)

  This needs to be wrapped in an inline rather than being a direct #define, the same as the call to __builtin_mul_overflow() above.

  **Call shape [`SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37936):**

  ```lm2
  math\sdl\size_add_check_overflow_builtin(input_a input_b input_ret)
  ```

  **Implementation in header:** [SDL_stdinc.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6147) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  Source: [SDL_stdinc.h:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6145) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916) · [SDL_stdinc.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6147) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcd709730f631ad8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37945)

  Multiply two integers, checking for overflow.

  **Result:** false on overflow, true if result is multiplied without overflow.

  **Call shape [`SDL_size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37945):**

  ```lm2
  math\sdl\size_mul_check_overflow(input_a input_b input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `a * b` would overflow, return false.

  Otherwise store `a * b` via ret and return true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_stdinc.h:6095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6095) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  Source: [SDL_stdinc.h:6078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6078) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916) · [SDL_stdinc.h:6095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6095) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b3c71e9704cbe86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_size_mul_check_overflow](https://wiki.libsdl.org/SDL3/SDL_size_mul_check_overflow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37954)

  This needs to be wrapped in an inline rather than being a direct #define, because __builtin_mul_overflow() is type-generic, but we want to be consistent about interpreting a and b as size_t.

  **Call shape [`SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37954):**

  ```lm2
  math\sdl\size_mul_check_overflow_builtin(input_a input_b input_ret)
  ```

  **Implementation in header:** [SDL_stdinc.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6109) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  Source: [SDL_stdinc.h:6106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6106) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916) · [SDL_stdinc.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-6109) · [LMX adapter: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cdbe3944ea49f52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L37575)

  Compute the square root of `x`.

  **Result:** square root of `x`.

  **LMX example:**

  ```lm2
  math\sdl\sqrt(81.0)
  ```

  Expected result — `9.0`.

  **Call shape [`SDL_sqrt`](../../docs/core_catalog/bindings/math.lm2#L37575):**

  ```lm2
  math\sdl\sqrt(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 <= x <= INF`

  Range: `0 <= y <= INF`

  This function operates on double-precision floating point values, use
  SDL_sqrtf for single-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_sqrtf

  </details>

  **C implementation:** [SDL_stdlib.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-466)

  Source: [SDL_stdinc.h:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5696) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484) · [SDL_stdinc.h:5720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5720) · [LMX adapter: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cd9ed001749fd0e).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_sqrt](https://wiki.libsdl.org/SDL3/SDL_sqrt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L37757)

  Compute the square root of `x`.

  **Result:** square root of `x`.

  **Call shape [`SDL_sqrtf`](../../docs/core_catalog/bindings/math.lm2#L37757):**

  ```lm2
  math\sdl\sqrtf(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Domain: `0 <= x <= INF`

  Range: `0 <= y <= INF`

  This function operates on single-precision floating point values, use
  SDL_sqrt for double-precision floats.

  This function may use a different approximation across different versions,
  platforms and configurations. i.e, it can return a different value given
  the same input on different machines or operating systems, or if SDL is
  updated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_sqrt

  </details>

  **C implementation:** [SDL_stdlib.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-475)

  Source: [SDL_stdinc.h:5722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5722) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666) · [SDL_stdinc.h:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-5746) · [LMX adapter: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_187058960e793da9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_sqrtf](https://wiki.libsdl.org/SDL3/SDL_sqrtf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L708)

  **Call shape [`lmx_cephes_airy`](../../docs/core_catalog/bindings/math.lm2#L708):**

  ```lm2
  math\cephes\airy(input_x input_ai input_aip input_bi input_bip)
  ```

  **C implementation:** [airy.c:838 (airy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fairy.c&lang=en#line-838)

  Source: [lmx_cephes.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-14) · [LMX adapter: math.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-695) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4471672649e43562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L83)

  **Call shape [`lmx_cephes_beta`](../../docs/core_catalog/bindings/math.lm2#L83):**

  ```lm2
  math\cephes\beta(input_a input_b)
  ```

  <a id="worked-capi_3d4cb6851988156f"></a>
  **LMX example · `lmx_cephes_beta`**

  With both parameters set to one, the beta integral has a constant integrand.

  ```lm2
  UniformWeight:
      return: double
      run:
          double: first := 1.0
          double: second := 1.0
          return: math\cephes\beta(first second)
  ```

  Integrating one from 0 to 1 gives 1.

  **C implementation:** [beta.c:80 (beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=en#line-80)

  Source: [lmx_cephes.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-23) · [LMX adapter: math.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3d4cb6851988156f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L278)

  **Call shape [`lmx_cephes_cbrt`](../../docs/core_catalog/bindings/math.lm2#L278):**

  ```lm2
  math\cephes\cbrt(input_x)
  ```

  <a id="worked-capi_86d2aa733a3ead84"></a>
  **LMX example · `lmx_cephes_cbrt`**

  A cube has a volume of 125 cm³.

  ```lm2
  CubeEdge:
      return: double
      run:
          double: volume := 125.0
          return: math\cephes\cbrt(volume)
  ```

  Each edge measures 5 cm.

  **C implementation:** [cbrt.c:61 (cbrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcbrt.c&lang=en#line-61)

  Source: [lmx_cephes.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-33) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_86d2aa733a3ead84).

  **Further reading:** [DevDocs: cbrt (related C operation)](https://devdocs.io/c/numeric/math/cbrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L318)

  **LMX example:**

  ```lm2
  math\cephes\erf(0.0)
  ```

  Expected result — `0.0`.

  **Call shape [`lmx_cephes_erf`](../../docs/core_catalog/bindings/math.lm2#L318):**

  ```lm2
  math\cephes\erf(input_x)
  ```

  **C implementation:** [ndtr.c:513 (erf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-513)

  Source: [lmx_cephes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-62) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_24f08cafb8396540).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L30)

  **Call shape [`lmx_cephes_erfc`](../../docs/core_catalog/bindings/math.lm2#L30):**

  ```lm2
  math\cephes\erfc(input_a)
  ```

  **C implementation:** [ndtr.c:435 (erfc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-435)

  Source: [lmx_cephes.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-63) · [LMX adapter: math.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2244a9b566f386bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L323)

  **Call shape [`lmx_cephes_exp`](../../docs/core_catalog/bindings/math.lm2#L323):**

  ```lm2
  math\cephes\exp(input_x)
  ```

  **C implementation:** [exp.c:154 (exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp.c&lang=en#line-154)

  Source: [lmx_cephes.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-64) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3a27dd670e4aa6a9).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L328)

  **Call shape [`lmx_cephes_exp10`](../../docs/core_catalog/bindings/math.lm2#L328):**

  ```lm2
  math\cephes\exp10(input_x)
  ```

  <a id="worked-capi_97202826a3bde671"></a>
  **LMX example · `lmx_cephes_exp10`**

  The prefix kilo means ten to the third power.

  ```lm2
  KilometreInMetres:
      return: double
      run:
          double: exponent := 3.0
          return: math\cephes\exp10(exponent)
  ```

  A kilometre contains 1,000 metres.

  **C implementation:** [exp10.c:173 (exp10)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp10.c&lang=en#line-173)

  Source: [lmx_cephes.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-65) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_97202826a3bde671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L333)

  **Call shape [`lmx_cephes_exp2`](../../docs/core_catalog/bindings/math.lm2#L333):**

  ```lm2
  math\cephes\exp2(input_x)
  ```

  <a id="worked-capi_c88e9af4ff5e26f6"></a>
  **LMX example · `lmx_cephes_exp2`**

  A colour code occupies eight bits. How many colours can it represent?

  ```lm2
  ColorCount:
      return: double
      run:
          double: bits := 8.0
          return: math\cephes\exp2(bits)
  ```

  Eight binary digits give 256 distinct codes.

  **C implementation:** [exp2.c:137 (exp2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp2.c&lang=en#line-137)

  Source: [lmx_cephes.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-66) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c88e9af4ff5e26f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L338)

  **Call shape [`lmx_cephes_expm1`](../../docs/core_catalog/bindings/math.lm2#L338):**

  ```lm2
  math\cephes\expm1(input_x)
  ```

  **C implementation:** [unity.c:89 (expm1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-89)

  Source: [lmx_cephes.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-67) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_967acf6696dc27a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L656)

  **Call shape [`lmx_cephes_expx2`](../../docs/core_catalog/bindings/math.lm2#L656):**

  ```lm2
  math\cephes\expx2(input_x input_sign)
  ```

  **C implementation:** [expx2.c:61 (expx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fexpx2.c&lang=en#line-61)

  Source: [lmx_cephes.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-68) · [LMX adapter: math.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-649) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_0bbde0c5eb7d50c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L353)

  **Call shape [`lmx_cephes_gamma`](../../docs/core_catalog/bindings/math.lm2#L353):**

  ```lm2
  math\cephes\gamma(input_x)
  ```

  <a id="worked-capi_6bf54a6c5d8fab87"></a>
  **LMX example · `lmx_cephes_gamma`**

  How many ways can five distinct books be arranged? Use Γ(6) = 5!.

  ```lm2
  Permutations:
      return: double
      run:
          double: argument := 6.0
          return: math\cephes\gamma(argument)
  ```

  There are 120 arrangements.

  **C implementation:** [gamma.c:324 (gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=en#line-324)

  Source: [lmx_cephes.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-75) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_6bf54a6c5d8fab87).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-gamma-factorial"></a>
  **Counting permutations with the gamma function**

  Five distinct tasks can be ordered in 5! ways. For a positive integer n, the gamma function satisfies Γ(n+1)=n!, so evaluate Γ(6). Also check Γ(1/2), which equals √π.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesGammaFactorial:
      return: int
      run:
          double: orders := math\gamma(6.0)
          double: half := math\gamma(0.5)
          Standard\assert(orders = 120.0)
          Standard\assert(math\fabs(half - math\sqrt(3.14159265358979323846)) < 1e-12)
          Standard\puts("permutations of five tasks = 120")
          return: 0
  ```

  There are 120 possible orders. The half-integer check illustrates how the gamma function extends factorials beyond integer arguments.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.lm3&lang=en&ref=main#line-1)

- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L621)

  **Call shape [`lmx_cephes_hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L621):**

  ```lm2
  math\cephes\hyp2f0(input_a input_b input_x input_type input_err)
  ```

  **C implementation:** [hyperg.c:288 (hyp2f0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=en#line-288)

  Source: [lmx_cephes.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-78) · [LMX adapter: math.lm2:605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-605) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c15fae9fbbe95bd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L107)

  **Call shape [`lmx_cephes_hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L107):**

  ```lm2
  math\cephes\hyp2f1(input_a input_b input_c input_x)
  ```

  **C implementation:** [hyp2f1.c:111 (hyp2f1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyp2f1.c&lang=en#line-111)

  Source: [lmx_cephes.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-79) · [LMX adapter: math.lm2:93](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-93) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_50287f84c7eb321c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L143)

  **Call shape [`lmx_cephes_hyperg`](../../docs/core_catalog/bindings/math.lm2#L143):**

  ```lm2
  math\cephes\hyperg(input_a input_b input_x)
  ```

  **C implementation:** [hyperg.c:87 (hyperg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=en#line-87)

  Source: [lmx_cephes.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-80) · [LMX adapter: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2ab82dd99bb7d232).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L358)

  **Call shape [`lmx_cephes_i0`](../../docs/core_catalog/bindings/math.lm2#L358):**

  ```lm2
  math\cephes\i0(input_x)
  ```

  **C implementation:** [i0.c:362 (i0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=en#line-362)

  Source: [lmx_cephes.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-82) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7b69cf027ab912fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L363)

  **Call shape [`lmx_cephes_i0e`](../../docs/core_catalog/bindings/math.lm2#L363):**

  ```lm2
  math\cephes\i0e(input_x)
  ```

  **C implementation:** [i0.c:382 (i0e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=en#line-382)

  Source: [lmx_cephes.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-83) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_59ef14d2fa826279).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L368)

  **Call shape [`lmx_cephes_i1`](../../docs/core_catalog/bindings/math.lm2#L368):**

  ```lm2
  math\cephes\i1(input_x)
  ```

  **C implementation:** [i1.c:362 (i1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=en#line-362)

  Source: [lmx_cephes.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-84) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b394033154b56874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L373)

  **Call shape [`lmx_cephes_i1e`](../../docs/core_catalog/bindings/math.lm2#L373):**

  ```lm2
  math\cephes\i1e(input_x)
  ```

  **C implementation:** [i1.c:384 (i1e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=en#line-384)

  Source: [lmx_cephes.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-85) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f40f329e00ddff66).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L154)

  **Call shape [`lmx_cephes_igam`](../../docs/core_catalog/bindings/math.lm2#L154):**

  ```lm2
  math\cephes\igam(input_a input_x)
  ```

  **C implementation:** [igam.c:176 (igam)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=en#line-176)

  Source: [lmx_cephes.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-86) · [LMX adapter: math.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ed9f71827176b4eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L160)

  **Call shape [`lmx_cephes_igamc`](../../docs/core_catalog/bindings/math.lm2#L160):**

  ```lm2
  math\cephes\igamc(input_a input_x)
  ```

  **C implementation:** [igam.c:101 (igamc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=en#line-101)

  Source: [lmx_cephes.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-87) · [LMX adapter: math.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ff5664c65ac90418).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L46)

  **Call shape [`lmx_cephes_igami`](../../docs/core_catalog/bindings/math.lm2#L46):**

  ```lm2
  math\cephes\igami(input_a input_y0)
  ```

  **C implementation:** [igami.c:66 (igami)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figami.c&lang=en#line-66)

  Source: [lmx_cephes.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-88) · [LMX adapter: math.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_30214e8682b4a6d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L232)

  **Call shape [`lmx_cephes_iv`](../../docs/core_catalog/bindings/math.lm2#L232):**

  ```lm2
  math\cephes\iv(input_v input_x)
  ```

  **C implementation:** [iv.c:68 (iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fiv.c&lang=en#line-68)

  Source: [lmx_cephes.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-93) · [LMX adapter: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4c2d3f6dc47dd96f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L378)

  **Call shape [`lmx_cephes_j0`](../../docs/core_catalog/bindings/math.lm2#L378):**

  ```lm2
  math\cephes\j0(input_x)
  ```

  **C implementation:** [j0.c:475 (j0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=en#line-475)

  Source: [lmx_cephes.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-94) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_616cc384f435c862).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-bessel-radial-node"></a>
  **The first node of a radial profile**

  A circular membrane has a radial profile described by the Bessel function J₀. Its normalized amplitude is one at the center. Check the first node at dimensionless radius 2.4048255577 and the sign on either side.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesBesselRadialNode:
      return: int
      run:
          double: node := 2.4048255576957728
          Standard\assert(math\j0(0.0) = 1.0)
          Standard\assert(math\fabs(math\j0(node)) < 1e-12)
          Standard\assert(math\j0(2.0) > 0.0)
          Standard\assert(math\j0(3.0) < 0.0)
          Standard\puts("first radial node = 2.4048255577")
          return: 0
  ```

  J₀(0)=1, the node value is nearly zero, and the sign changes from positive to negative between radii 2 and 3. This separates the central region from the next ring.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.lm3&lang=en&ref=main#line-1)

- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L383)

  **Call shape [`lmx_cephes_j1`](../../docs/core_catalog/bindings/math.lm2#L383):**

  ```lm2
  math\cephes\j1(input_x)
  ```

  **C implementation:** [j1.c:461 (j1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=en#line-461)

  Source: [lmx_cephes.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-95) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fde57f70be327a65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L816)

  **Call shape [`lmx_cephes_jn`](../../docs/core_catalog/bindings/math.lm2#L816):**

  ```lm2
  math\cephes\jn(input_n input_x)
  ```

  **C implementation:** [jn.c:58 (jn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjn.c&lang=en#line-58)

  Source: [lmx_cephes.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-96) · [LMX adapter: math.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_017328047092df67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L212)

  **Call shape [`lmx_cephes_jv`](../../docs/core_catalog/bindings/math.lm2#L212):**

  ```lm2
  math\cephes\jv(input_n input_x)
  ```

  **C implementation:** [jv.c:92 (jv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjv.c&lang=en#line-92)

  Source: [lmx_cephes.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-97) · [LMX adapter: math.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-205) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fbe34eb57b8fec77).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L388)

  **Call shape [`lmx_cephes_k0`](../../docs/core_catalog/bindings/math.lm2#L388):**

  ```lm2
  math\cephes\k0(input_x)
  ```

  **C implementation:** [k0.c:288 (k0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=en#line-288)

  Source: [lmx_cephes.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-98) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8a8f219dc59e0f23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L393)

  **Call shape [`lmx_cephes_k0e`](../../docs/core_catalog/bindings/math.lm2#L393):**

  ```lm2
  math\cephes\k0e(input_x)
  ```

  **C implementation:** [k0.c:313 (k0e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=en#line-313)

  Source: [lmx_cephes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-99) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7783b2f99901ada6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L398)

  **Call shape [`lmx_cephes_k1`](../../docs/core_catalog/bindings/math.lm2#L398):**

  ```lm2
  math\cephes\k1(input_x)
  ```

  **C implementation:** [k1.c:291 (k1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=en#line-291)

  Source: [lmx_cephes.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-100) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_082329147ff27dab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L403)

  **Call shape [`lmx_cephes_k1e`](../../docs/core_catalog/bindings/math.lm2#L403):**

  ```lm2
  math\cephes\k1e(input_x)
  ```

  **C implementation:** [k1.c:316 (k1e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=en#line-316)

  Source: [lmx_cephes.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-101) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fe3606bfbf803200).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L794)

  **Call shape [`lmx_cephes_kn`](../../docs/core_catalog/bindings/math.lm2#L794):**

  ```lm2
  math\cephes\kn(input_nn input_x)
  ```

  **C implementation:** [kn.c:94 (kn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fkn.c&lang=en#line-94)

  Source: [lmx_cephes.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-102) · [LMX adapter: math.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-787) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1f8627eb51453e62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L89)

  **Call shape [`lmx_cephes_lbeta`](../../docs/core_catalog/bindings/math.lm2#L89):**

  ```lm2
  math\cephes\lbeta(input_a input_b)
  ```

  **C implementation:** [beta.c:140 (lbeta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=en#line-140)

  Source: [lmx_cephes.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-105) · [LMX adapter: math.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c9fb036b4deff8fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L408)

  **Call shape [`lmx_cephes_lgam`](../../docs/core_catalog/bindings/math.lm2#L408):**

  ```lm2
  math\cephes\lgam(input_x)
  ```

  **C implementation:** [gamma.c:577 (lgam)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=en#line-577)

  Source: [lmx_cephes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-107) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_80a79e8e9c782b07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L413)

  **Call shape [`lmx_cephes_log`](../../docs/core_catalog/bindings/math.lm2#L413):**

  ```lm2
  math\cephes\log(input_x)
  ```

  **C implementation:** [log.c:209 (log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog.c&lang=en#line-209)

  Source: [lmx_cephes.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-108) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b3a357fa97b30a34).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L418)

  **Call shape [`lmx_cephes_log10`](../../docs/core_catalog/bindings/math.lm2#L418):**

  ```lm2
  math\cephes\log10(input_x)
  ```

  <a id="worked-capi_edf5bff2e4c2e8d0"></a>
  **LMX example · `lmx_cephes_log10`**

  Two scales differ by a factor of 10,000.

  ```lm2
  ScaleOrders:
      return: double
      run:
          double: ratio := 10000.0
          return: math\cephes\log10(ratio)
  ```

  The scales are four orders of magnitude apart.

  **C implementation:** [log10.c:157 (log10)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog10.c&lang=en#line-157)

  Source: [lmx_cephes.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-109) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_edf5bff2e4c2e8d0).

  **Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L423)

  **Call shape [`lmx_cephes_log1p`](../../docs/core_catalog/bindings/math.lm2#L423):**

  ```lm2
  math\cephes\log1p(input_x)
  ```

  **C implementation:** [unity.c:56 (log1p)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-56)

  Source: [lmx_cephes.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-110) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ac06760dd65e0edb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-small-relative-change"></a>
  **A small relative change without cancellation**

  A quantity changes by a relative amount of 10⁻¹². Convert the change to a logarithmic scale with log1p, then recover it with expm1. These functions evaluate log(1+x) and exp(x)−1 directly, avoiding subtraction of nearly equal numbers.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesSmallRelativeChange:
      return: int
      run:
          double: relativeChange := 1e-12
          double: logarithmicChange := math\log1p(relativeChange)
          double: recovered := math\expm1(logarithmicChange)
          Standard\assert(logarithmicChange > 0.0)
          Standard\assert(math\fabs(recovered - relativeChange) < 1e-27)
          Standard\puts("relative change recovered = 1e-12")
          return: 0
  ```

  The round trip preserves the relative change to an absolute error below 10⁻²⁷. This is useful when accumulating very small changes.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.lm3&lang=en&ref=main#line-1)

- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L428)

  **Call shape [`lmx_cephes_log2`](../../docs/core_catalog/bindings/math.lm2#L428):**

  ```lm2
  math\cephes\log2(input_x)
  ```

  <a id="worked-capi_8e816e1b7f7cfe00"></a>
  **LMX example · `lmx_cephes_log2`**

  Encode a choice among 32 options.

  ```lm2
  ChoiceBits:
      return: double
      run:
          double: choices := 32.0
          return: math\cephes\log2(choices)
  ```

  Five bits suffice because 2⁵ = 32.

  **C implementation:** [log2.c:218 (log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog2.c&lang=en#line-218)

  Source: [lmx_cephes.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-111) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8e816e1b7f7cfe00).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L588)

  **Call shape [`lmx_cephes_onef2`](../../docs/core_catalog/bindings/math.lm2#L588):**

  ```lm2
  math\cephes\onef2(input_a input_b input_c input_x input_err)
  ```

  **C implementation:** [struve.c:60 (onef2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-60)

  Source: [lmx_cephes.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-118) · [LMX adapter: math.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3887f01ee3306290).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L528)

  **Call shape [`lmx_cephes_pow`](../../docs/core_catalog/bindings/math.lm2#L528):**

  ```lm2
  math\cephes\pow(input_x input_y)
  ```

  **C implementation:** [pow.c:366 (pow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpow.c&lang=en#line-366)

  Source: [lmx_cephes.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-124) · [LMX adapter: math.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e6847b79377ea5d9).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L633)

  **Call shape [`lmx_cephes_powi`](../../docs/core_catalog/bindings/math.lm2#L633):**

  ```lm2
  math\cephes\powi(input_x input_nn)
  ```

  <a id="worked-capi_3e15da4c096424a9"></a>
  **LMX example · `lmx_cephes_powi`**

  A grid has eight cells along each of its three axes.

  ```lm2
  GridCells:
      return: double
      run:
          double: side := 8.0
          int: dimensions := 3
          return: math\cephes\powi(side dimensions)
  ```

  It contains 512 cells.

  **C implementation:** [powi.c:57 (powi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpowi.c&lang=en#line-57)

  Source: [lmx_cephes.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-125) · [LMX adapter: math.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-626) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_3e15da4c096424a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L433)

  **Call shape [`lmx_cephes_psi`](../../docs/core_catalog/bindings/math.lm2#L433):**

  ```lm2
  math\cephes\psi(input_x)
  ```

  **C implementation:** [psi.c:122 (psi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fpsi.c&lang=en#line-122)

  Source: [lmx_cephes.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-126) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9c1524978f2145f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L458)

  **Call shape [`lmx_cephes_sqrt`](../../docs/core_catalog/bindings/math.lm2#L458):**

  ```lm2
  math\cephes\sqrt(input_x)
  ```

  <a id="worked-capi_ea061486af6a4996"></a>
  **LMX example · `lmx_cephes_sqrt`**

  A square plot covers 144 m².

  ```lm2
  SquareSide:
      return: double
      run:
          double: area := 144.0
          return: math\cephes\sqrt(area)
  ```

  Each side measures 12 m.

  **C implementation:** [sqrt.c:57 (sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsqrt.c&lang=en#line-57)

  Source: [lmx_cephes.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-135) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ea061486af6a4996).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L600)

  **Call shape [`lmx_cephes_threef0`](../../docs/core_catalog/bindings/math.lm2#L600):**

  ```lm2
  math\cephes\threef0(input_a input_b input_c input_x input_err)
  ```

  **C implementation:** [struve.c:129 (threef0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-129)

  Source: [lmx_cephes.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-142) · [LMX adapter: math.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b682b2a0c3c3a97c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L478)

  **Call shape [`lmx_cephes_y0`](../../docs/core_catalog/bindings/math.lm2#L478):**

  ```lm2
  math\cephes\y0(input_x)
  ```

  **C implementation:** [j0.c:518 (y0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=en#line-518)

  Source: [lmx_cephes.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-143) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_85e7ada6e657044e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L483)

  **Call shape [`lmx_cephes_y1`](../../docs/core_catalog/bindings/math.lm2#L483):**

  ```lm2
  math\cephes\y1(input_x)
  ```

  **C implementation:** [j1.c:490 (y1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=en#line-490)

  Source: [lmx_cephes.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-144) · [LMX adapter: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_978dd0d6fe5fa5f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L822)

  **Call shape [`lmx_cephes_yn`](../../docs/core_catalog/bindings/math.lm2#L822):**

  ```lm2
  math\cephes\yn(input_n input_x)
  ```

  **C implementation:** [yn.c:65 (yn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fyn.c&lang=en#line-65)

  Source: [lmx_cephes.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-145) · [LMX adapter: math.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a8eb03180ce9191b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L244)

  **Call shape [`lmx_cephes_yv`](../../docs/core_catalog/bindings/math.lm2#L244):**

  ```lm2
  math\cephes\yv(input_v input_x)
  ```

  **C implementation:** [struve.c:280 (yv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-280)

  Source: [lmx_cephes.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-146) · [LMX adapter: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8c7bbe4f67ddc74f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="example-capi_7cd9ed001749fd0e"></a>
### LMX example · `SDL_sqrt`

A square has area 81. Take the square root to get the side length and then calculate the perimeter.

```lm2
SquarePerimeter:
    return: double
    run:
        double: area := 81.0
        double: side := math\sdl\sqrt(area)
        return: side * 4.0
```

Each side measures 9. Multiplying by four gives a perimeter of 36.

[`SDL_sqrt`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cd9ed001749fd0e) · [Reference inputs](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L59)

**Practical examples**

- [Find the intersection of two rectangles](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#scenario-more_systems_sdl_rect_intersection)

<a id="example-capi_24f08cafb8396540"></a>
### LMX example · `lmx_cephes_erf`

Find the probability below the centre of a standard normal distribution. At the centre the argument of the error function is zero.

```lm2
NormalMidpoint:
    return: double
    run:
        double: offset := 0.0
        double: errorFunction := math\cephes\erf(offset)
        return: (errorFunction + 1.0) / 2.0
```

The error function returns 0. Rescaling gives 0.5, as half the probability lies below the centre.

[`lmx_cephes_erf`](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_24f08cafb8396540) · [Reference inputs](../../docs/core_catalog/bindings/base_cephes.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/base_cephes.help.lm2#L54)

**Practical examples**

- [The first node of a radial profile](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-bessel-radial-node)
- [The probability of accepting a batch](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-binomial-inspection)
- [A sensor calibration polynomial](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-calibration-polynomial)
- [Counting permutations with the gamma function](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-gamma-factorial)
- [A cutoff for the highest five percent](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-normal-quantile)
- [Measurements within tolerance](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-normal-tolerance)
- [The probability of exceeding capacity](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-poisson-capacity)
- [A small relative change without cancellation](../../docs/core_catalog/bindings/help/base_cephes.md#scenario-cephes-small-relative-change)

<a id="purpose-complex"></a>
## Complex arithmetic

Complex operations process real and imaginary parts together. Magnitude returns a real value; arithmetic operations retain a complex result.

| Arguments | Meaning and use |
| --- | --- |
| `z`, `a`, `b` | Complex numbers with real and imaginary parts. `cmov(a, b)` copies `a` into `b`; `cneg(a)` modifies `a` in place. |
| `w`, `c` | Complex-result destination. Cephes `csub`/`cdiv` use the order `b−a` and `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L1006)

  **Call shape [`lmx_cephes_cabs`](../../docs/core_catalog/bindings/math.lm2#L1006):**

  ```lm2
  math\cephes\cabs(input_z)
  ```

  <a id="worked-capi_c97bb84f7b8a882e"></a>
  **LMX example · `lmx_cephes_cabs`**

  Measure how far the result of `cabs` lies from `reference`.

  ```lm2
  double: observed := math\cephes\cabs(z)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [cmplx.c:276 (cabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-276)

  Source: [lmx_cephes.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-25) · [LMX adapter: math.lm2:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1001) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c97bb84f7b8a882e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L1016)

  **Call shape [`lmx_cephes_cacos`](../../docs/core_catalog/bindings/math.lm2#L1016):**

  ```lm2
  math\cephes\cacos(input_z input_w)
  ```

  **C implementation:** [clog.c:642 (cacos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-642)

  Source: [lmx_cephes.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-26) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4b1dc55e36f737b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L1022)

  **Call shape [`lmx_cephes_cacosh`](../../docs/core_catalog/bindings/math.lm2#L1022):**

  ```lm2
  math\cephes\cacosh(input_z input_w)
  ```

  **C implementation:** [clog.c:887 (cacosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-887)

  Source: [lmx_cephes.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-27) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_039f19eaace562ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L964)

  **Call shape [`lmx_cephes_cadd`](../../docs/core_catalog/bindings/math.lm2#L964):**

  ```lm2
  math\cephes\cadd(input_a input_b input_c)
  ```

  **C implementation:** [cmplx.c:109 (cadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-109)

  Source: [lmx_cephes.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-28) · [LMX adapter: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1891ff982e551417).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L1028)

  **Call shape [`lmx_cephes_casin`](../../docs/core_catalog/bindings/math.lm2#L1028):**

  ```lm2
  math\cephes\casin(input_z input_w)
  ```

  **C implementation:** [clog.c:524 (casin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-524)

  Source: [lmx_cephes.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-29) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a4023a9b571e4acf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L1034)

  **Call shape [`lmx_cephes_casinh`](../../docs/core_catalog/bindings/math.lm2#L1034):**

  ```lm2
  math\cephes\casinh(input_z input_w)
  ```

  **C implementation:** [clog.c:805 (casinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-805)

  Source: [lmx_cephes.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-30) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8db993ade65f90c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L1040)

  **Call shape [`lmx_cephes_catan`](../../docs/core_catalog/bindings/math.lm2#L1040):**

  ```lm2
  math\cephes\catan(input_z input_w)
  ```

  **C implementation:** [clog.c:697 (catan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-697)

  Source: [lmx_cephes.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-31) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_780145de0f7f77a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L1046)

  **Call shape [`lmx_cephes_catanh`](../../docs/core_catalog/bindings/math.lm2#L1046):**

  ```lm2
  math\cephes\catanh(input_z input_w)
  ```

  **C implementation:** [clog.c:971 (catanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-971)

  Source: [lmx_cephes.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-32) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9d6ff6c332ef7299).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L1052)

  **Call shape [`lmx_cephes_ccos`](../../docs/core_catalog/bindings/math.lm2#L1052):**

  ```lm2
  math\cephes\ccos(input_z input_w)
  ```

  **C implementation:** [clog.c:255 (ccos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-255)

  Source: [lmx_cephes.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-34) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_9f23fa66d705619d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L1058)

  **Call shape [`lmx_cephes_ccosh`](../../docs/core_catalog/bindings/math.lm2#L1058):**

  ```lm2
  math\cephes\ccosh(input_z input_w)
  ```

  **C implementation:** [clog.c:847 (ccosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-847)

  Source: [lmx_cephes.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-35) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f4edcf6aa4e1abbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L1064)

  **Call shape [`lmx_cephes_ccot`](../../docs/core_catalog/bindings/math.lm2#L1064):**

  ```lm2
  math\cephes\ccot(input_z input_w)
  ```

  **C implementation:** [clog.c:365 (ccot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-365)

  Source: [lmx_cephes.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-36) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_21d837b2e725e75e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L971)

  **Call shape [`lmx_cephes_cdiv`](../../docs/core_catalog/bindings/math.lm2#L971):**

  ```lm2
  math\cephes\cdiv(input_a input_b input_c)
  ```

  **C implementation:** [cmplx.c:147 (cdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-147)

  Source: [lmx_cephes.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-37) · [LMX adapter: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_849cbfc54ee1a1ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L1070)

  **Call shape [`lmx_cephes_cexp`](../../docs/core_catalog/bindings/math.lm2#L1070):**

  ```lm2
  math\cephes\cexp(input_z input_w)
  ```

  **C implementation:** [clog.c:142 (cexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-142)

  Source: [lmx_cephes.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-39) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_64ce623adcbb719c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L1076)

  **Call shape [`lmx_cephes_clog`](../../docs/core_catalog/bindings/math.lm2#L1076):**

  ```lm2
  math\cephes\clog(input_z input_w)
  ```

  **C implementation:** [clog.c:86 (clog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-86)

  Source: [lmx_cephes.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-44) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_1bd2a7b9cb6cd14d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L933)

  **Call shape [`lmx_cephes_cmov`](../../docs/core_catalog/bindings/math.lm2#L933):**

  ```lm2
  math\cephes\cmov(input_a input_b)
  ```

  **C implementation:** [cmplx.c:177 (cmov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-177)

  Source: [lmx_cephes.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-45) · [LMX adapter: math.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-927) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b0d7f99d1ecf9620).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L978)

  **Call shape [`lmx_cephes_cmul`](../../docs/core_catalog/bindings/math.lm2#L978):**

  ```lm2
  math\cephes\cmul(input_a input_b input_c)
  ```

  **C implementation:** [cmplx.c:132 (cmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-132)

  Source: [lmx_cephes.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-46) · [LMX adapter: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4a7215282768c204).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L952)

  **Call shape [`lmx_cephes_cneg`](../../docs/core_catalog/bindings/math.lm2#L952):**

  ```lm2
  math\cephes\cneg(input_a)
  ```

  **C implementation:** [cmplx.c:192 (cneg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-192)

  Source: [lmx_cephes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-47) · [LMX adapter: math.lm2:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-948) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_38193f032414c977).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L997)

  **Call shape [`lmx_cephes_cpow`](../../docs/core_catalog/bindings/math.lm2#L997):**

  ```lm2
  math\cephes\cpow(input_a input_z input_w)
  ```

  **C implementation:** [clog.c:1018 (cpow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-1018)

  Source: [lmx_cephes.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-54) · [LMX adapter: math.lm2:989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-989) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2cdb10261f5d1854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L1082)

  **Call shape [`lmx_cephes_csin`](../../docs/core_catalog/bindings/math.lm2#L1082):**

  ```lm2
  math\cephes\csin(input_z input_w)
  ```

  **C implementation:** [clog.c:187 (csin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-187)

  Source: [lmx_cephes.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-55) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_27e9f2e9c2935760).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L1088)

  **Call shape [`lmx_cephes_csinh`](../../docs/core_catalog/bindings/math.lm2#L1088):**

  ```lm2
  math\cephes\csinh(input_z input_w)
  ```

  **C implementation:** [clog.c:765 (csinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-765)

  Source: [lmx_cephes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-56) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_87b33880182eb270).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L1094)

  **Call shape [`lmx_cephes_csqrt`](../../docs/core_catalog/bindings/math.lm2#L1094):**

  ```lm2
  math\cephes\csqrt(input_z input_w)
  ```

  **C implementation:** [cmplx.c:390 (csqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-390)

  Source: [lmx_cephes.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-57) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_fa5883bd46bf232c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L985)

  **Call shape [`lmx_cephes_csub`](../../docs/core_catalog/bindings/math.lm2#L985):**

  ```lm2
  math\cephes\csub(input_a input_b input_c)
  ```

  **C implementation:** [cmplx.c:121 (csub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-121)

  Source: [lmx_cephes.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-58) · [LMX adapter: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_476aee6ffab92ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L1100)

  **Call shape [`lmx_cephes_ctan`](../../docs/core_catalog/bindings/math.lm2#L1100):**

  ```lm2
  math\cephes\ctan(input_z input_w)
  ```

  **C implementation:** [clog.c:304 (ctan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-304)

  Source: [lmx_cephes.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-59) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a0e696bf7526bb41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L1106)

  **Call shape [`lmx_cephes_ctanh`](../../docs/core_catalog/bindings/math.lm2#L1106):**

  ```lm2
  math\cephes\ctanh(input_z input_w)
  ```

  **C implementation:** [clog.c:929 (ctanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-929)

  Source: [lmx_cephes.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-60) · [LMX adapter: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_d851703cf6a9eb23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-polynomials"></a>
## Polynomial evaluation

Supply coefficients in the order expected by the chosen evaluator. Evaluating a polynomial and finding its roots are separate tasks.

| Arguments | Meaning and use |
| --- | --- |
| `x` | Evaluation point for the polynomial or series. |
| `coef`, `N` | Horner coefficients in descending powers and degree N: `polevl` reads N+1 coefficients; `p1evl` assumes the leading coefficient is 1. |
| `array`, `n` | Chebyshev-series coefficients and their count. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L670)

  **Call shape [`lmx_cephes_chbevl`](../../docs/core_catalog/bindings/math.lm2#L670):**

  ```lm2
  math\cephes\chbevl(input_x input_array input_n)
  ```

  **C implementation:** [chbevl.c:60 (chbevl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fchbevl.c&lang=en#line-60)

  Source: [lmx_cephes.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-40) · [LMX adapter: math.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-661) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_66074631b0733a60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L683)

  **Call shape [`lmx_cephes_p1evl`](../../docs/core_catalog/bindings/math.lm2#L683):**

  ```lm2
  math\cephes\p1evl(input_x input_coef input_N)
  ```

  <a id="worked-capi_a055bd6490b30c33"></a>
  **LMX example · `lmx_cephes_p1evl`**

  Evaluate x² + 2x + 3 at x = 4. The array at coefficients holds 2 and 3. The leading coefficient 1 is implicit.

  ```lm2
  double: x := 4.0
  int: degree := 2
  double: value := math\cephes\p1evl(x coefficients degree)
  ```

  The result is 16 + 8 + 3 = 27.

  **C implementation:** [polevl.c:79 (p1evl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=en#line-79)

  Source: [lmx_cephes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-119) · [LMX adapter: math.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a055bd6490b30c33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L690)

  **Call shape [`lmx_cephes_polevl`](../../docs/core_catalog/bindings/math.lm2#L690):**

  ```lm2
  math\cephes\polevl(input_x input_coef input_N)
  ```

  **C implementation:** [polevl.c:53 (polevl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=en#line-53)

  Source: [lmx_cephes.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-123) · [LMX adapter: math.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_36c7d9582c3b9667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-calibration-polynomial"></a>
  **A sensor calibration polynomial**

  A sensor reports the raw value 3. The calibration formula 2x² − 3x + 5 converts it to a measurement. Pass the coefficients to Cephes from the highest power to the constant term, together with degree 2.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CalibrationPolynomial:
      return: int
      run:
          [3]double: coefficients := [2.0, -3.0, 5.0]
          double: measurement := math\polevl(3.0 @coefficients[0] 2)
          Standard\assert(measurement = 14.0)
          Standard\puts("calibrated = 14")
          return: 0
  ```

  The calibrated value is 14. The same coefficient array can be reused for subsequent readings.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.lm3&lang=en&ref=main#line-1)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `k`, `n`, `p` | Event/trial counts and probability for binomial or negative-binomial distributions. |
| `x`, `y`, `y0` | CDF evaluation point or probability for the inverse function. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Shape parameters, degrees of freedom or mean of the respective distribution. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L869)

  **Call shape [`lmx_cephes_bdtr`](../../docs/core_catalog/bindings/math.lm2#L869):**

  ```lm2
  math\cephes\bdtr(input_k input_n input_p)
  ```

  **C implementation:** [bdtr.c:198 (bdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-198)

  Source: [lmx_cephes.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-20) · [LMX adapter: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_944098d887a1b712).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-binomial-inspection"></a>
  **The probability of accepting a batch**

  Inspect 10 independent items, each with defect probability 0.1. Accept the batch if at most one defect is found. The binomial cumulative function bdtr adds the probabilities of zero and one defects.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesBinomialInspection:
      return: int
      run:
          double: accepted := math\bdtr(1 10 0.1)
          double: rejected := math\bdtrc(1 10 0.1)
          Standard\assert(math\fabs(accepted - 0.7360989291) < 1e-12)
          Standard\assert(math\fabs(accepted + rejected - 1.0) < 1e-12)
          Standard\puts("accept = 0.7360989291; reject = 0.2639010709")
          return: 0
  ```

  Acceptance probability is 0.7360989291 and rejection probability is 0.2639010709. Together they sum to one.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.lm3&lang=en&ref=main#line-1)

- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L876)

  **Call shape [`lmx_cephes_bdtrc`](../../docs/core_catalog/bindings/math.lm2#L876):**

  ```lm2
  math\cephes\bdtrc(input_k input_n input_p)
  ```

  **C implementation:** [bdtr.c:160 (bdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-160)

  Source: [lmx_cephes.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-21) · [LMX adapter: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_cade60fb8ada0294).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L910)

  **Call shape [`lmx_cephes_bdtri`](../../docs/core_catalog/bindings/math.lm2#L910):**

  ```lm2
  math\cephes\bdtri(input_k input_n input_y)
  ```

  **C implementation:** [bdtr.c:230 (bdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-230)

  Source: [lmx_cephes.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-22) · [LMX adapter: math.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-901) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b89a6ce7ab3a785c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L120)

  **Call shape [`lmx_cephes_btdtr`](../../docs/core_catalog/bindings/math.lm2#L120):**

  ```lm2
  math\cephes\btdtr(input_a input_b input_x)
  ```

  **C implementation:** [btdtr.c:59 (btdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbtdtr.c&lang=en#line-59)

  Source: [lmx_cephes.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-24) · [LMX adapter: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_97ca91320d4524d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L171)

  **Call shape [`lmx_cephes_chdtr`](../../docs/core_catalog/bindings/math.lm2#L171):**

  ```lm2
  math\cephes\chdtr(input_df input_x)
  ```

  **C implementation:** [chdtr.c:173 (chdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-173)

  Source: [lmx_cephes.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-41) · [LMX adapter: math.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_4b624741c193ecc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L177)

  **Call shape [`lmx_cephes_chdtrc`](../../docs/core_catalog/bindings/math.lm2#L177):**

  ```lm2
  math\cephes\chdtrc(input_df input_x)
  ```

  **C implementation:** [chdtr.c:159 (chdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-159)

  Source: [lmx_cephes.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-42) · [LMX adapter: math.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7bd4717bd33137aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L188)

  **Call shape [`lmx_cephes_chdtri`](../../docs/core_catalog/bindings/math.lm2#L188):**

  ```lm2
  math\cephes\chdtri(input_df input_y)
  ```

  **C implementation:** [chdtr.c:187 (chdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-187)

  Source: [lmx_cephes.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-43) · [LMX adapter: math.lm2:181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-181) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_604d86165337f9ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L943)

  **Call shape [`lmx_cephes_drand`](../../docs/core_catalog/bindings/math.lm2#L943):**

  ```lm2
  math\cephes\drand(input_a)
  ```

  **C implementation:** [drand.c:106 (drand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fdrand.c&lang=en#line-106)

  Source: [lmx_cephes.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-61) · [LMX adapter: math.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-938) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_abc34594e0e81356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L836)

  **Call shape [`lmx_cephes_fdtr`](../../docs/core_catalog/bindings/math.lm2#L836):**

  ```lm2
  math\cephes\fdtr(input_ia input_ib input_x)
  ```

  **C implementation:** [fdtr.c:190 (fdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-190)

  Source: [lmx_cephes.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-70) · [LMX adapter: math.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_c453e31f54c0feda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L843)

  **Call shape [`lmx_cephes_fdtrc`](../../docs/core_catalog/bindings/math.lm2#L843):**

  ```lm2
  math\cephes\fdtrc(input_ia input_ib input_x)
  ```

  **C implementation:** [fdtr.c:171 (fdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-171)

  Source: [lmx_cephes.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-71) · [LMX adapter: math.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_996fbef5919c8956).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L856)

  **Call shape [`lmx_cephes_fdtri`](../../docs/core_catalog/bindings/math.lm2#L856):**

  ```lm2
  math\cephes\fdtri(input_ia input_ib input_y)
  ```

  **C implementation:** [fdtr.c:209 (fdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-209)

  Source: [lmx_cephes.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-72) · [LMX adapter: math.lm2:847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-847) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_dcae7805832092b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L127)

  **Call shape [`lmx_cephes_gdtr`](../../docs/core_catalog/bindings/math.lm2#L127):**

  ```lm2
  math\cephes\gdtr(input_a input_b input_x)
  ```

  **C implementation:** [gdtr.c:106 (gdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=en#line-106)

  Source: [lmx_cephes.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-76) · [LMX adapter: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_41ebe945bc9f9968).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L134)

  **Call shape [`lmx_cephes_gdtrc`](../../docs/core_catalog/bindings/math.lm2#L134):**

  ```lm2
  math\cephes\gdtrc(input_a input_b input_x)
  ```

  **C implementation:** [gdtr.c:120 (gdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=en#line-120)

  Source: [lmx_cephes.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-77) · [LMX adapter: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_566a23eb87d7595d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L221)

  **Call shape [`lmx_cephes_kolmogi`](../../docs/core_catalog/bindings/math.lm2#L221):**

  ```lm2
  math\cephes\kolmogi(input_p)
  ```

  **C implementation:** [kolmogorov.c:160 (kolmogi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-160)

  Source: [lmx_cephes.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-103) · [LMX adapter: math.lm2:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-216) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_8d0c572c6f8a0a5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L537)

  **Call shape [`lmx_cephes_kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L537):**

  ```lm2
  math\cephes\kolmogorov(input_y)
  ```

  **C implementation:** [kolmogorov.c:93 (kolmogorov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-93)

  Source: [lmx_cephes.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-104) · [LMX adapter: math.lm2:532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-532) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_352d21b2df962a7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L883)

  **Call shape [`lmx_cephes_nbdtr`](../../docs/core_catalog/bindings/math.lm2#L883):**

  ```lm2
  math\cephes\nbdtr(input_k input_n input_p)
  ```

  **C implementation:** [nbdtr.c:147 (nbdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-147)

  Source: [lmx_cephes.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-113) · [LMX adapter: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_ea507ad91d925964).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L890)

  **Call shape [`lmx_cephes_nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L890):**

  ```lm2
  math\cephes\nbdtrc(input_k input_n input_p)
  ```

  **C implementation:** [nbdtr.c:125 (nbdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-125)

  Source: [lmx_cephes.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-114) · [LMX adapter: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_7807d590b7e6205e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L897)

  **Call shape [`lmx_cephes_nbdtri`](../../docs/core_catalog/bindings/math.lm2#L897):**

  ```lm2
  math\cephes\nbdtri(input_k input_n input_p)
  ```

  **C implementation:** [nbdtr.c:168 (nbdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-168)

  Source: [lmx_cephes.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-115) · [LMX adapter: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b073c73baa3ee385).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L35)

  **Call shape [`lmx_cephes_ndtr`](../../docs/core_catalog/bindings/math.lm2#L35):**

  ```lm2
  math\cephes\ndtr(input_a)
  ```

  <a id="worked-capi_b6c2d7ef91645c69"></a>
  **LMX example · `lmx_cephes_ndtr`**

  What is the probability that a normally distributed value lies below its mean?

  ```lm2
  BelowAverage:
      return: double
      run:
          double: deviations := 0.0
          return: math\cephes\ndtr(deviations)
  ```

  By symmetry the probability is 0.5.

  **C implementation:** [ndtr.c:404 (ndtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-404)

  Source: [lmx_cephes.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-116) · [LMX adapter: math.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_b6c2d7ef91645c69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-normal-tolerance"></a>
  **Measurements within tolerance**

  Measurement error is normally distributed with mean 0 and standard deviation 0.5 mm. Find the proportion within ±1 mm by standardizing both limits and subtracting their cumulative probabilities.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesNormalTolerance:
      return: int
      run:
          double: sigma := 0.5
          double: probability := math\ndtr(1.0 / sigma) - math\ndtr(-1.0 / sigma)
          Standard\assert(math\fabs(probability - 0.9544997361036416) < 1e-12)
          Standard\puts("within tolerance = 95.45%")
          return: 0
  ```

  About 95.45% of measurements meet the tolerance. ndtr returns the probability to the left of a limit, so an interval requires two calls.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.lm3&lang=en&ref=main#line-1)

- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L546)

  **Call shape [`lmx_cephes_ndtri`](../../docs/core_catalog/bindings/math.lm2#L546):**

  ```lm2
  math\cephes\ndtri(input_y0)
  ```

  <a id="worked-capi_f95e398fdfa64a9a"></a>
  **LMX example · `lmx_cephes_ndtri`**

  Find the median of a standard normal distribution from a cumulative probability of 0.5.

  ```lm2
  MedianPosition:
      return: double
      run:
          double: probability := 0.5
          return: math\cephes\ndtri(probability)
  ```

  Half the distribution lies below zero. The median is 0.

  **C implementation:** [ndtri.c:372 (ndtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtri.c&lang=en#line-372)

  Source: [lmx_cephes.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-117) · [LMX adapter: math.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-541) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_f95e398fdfa64a9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-normal-quantile"></a>
  **A cutoff for the highest five percent**

  Results have mean 100 and standard deviation 15. Find the cutoff exceeded by 5% of results. The inverse cumulative function ndtri gives the standardized coordinate for probability 0.95; convert it back to the original scale.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesNormalQuantile:
      return: int
      run:
          double: z := math\ndtri(0.95)
          double: cutoff := 100.0 + 15.0 * z
          Standard\assert(math\fabs(cutoff - 124.67280440427209) < 1e-10)
          Standard\assert(math\fabs(math\ndtr(z) - 0.95) < 1e-12)
          Standard\puts("95th percentile = 124.673")
          return: 0
  ```

  The cutoff is approximately 124.673. Applying ndtr to the standardized cutoff recovers probability 0.95.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.lm3&lang=en&ref=main#line-1)

- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L733)

  **Call shape [`lmx_cephes_pdtr`](../../docs/core_catalog/bindings/math.lm2#L733):**

  ```lm2
  math\cephes\pdtr(input_k input_m)
  ```

  **C implementation:** [pdtr.c:154 (pdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-154)

  Source: [lmx_cephes.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-120) · [LMX adapter: math.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_16fdb4ea79d2f459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L739)

  **Call shape [`lmx_cephes_pdtrc`](../../docs/core_catalog/bindings/math.lm2#L739):**

  ```lm2
  math\cephes\pdtrc(input_k input_m)
  ```

  **C implementation:** [pdtr.c:137 (pdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-137)

  Source: [lmx_cephes.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-121) · [LMX adapter: math.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_091c70c14424b659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-poisson-capacity"></a>
  **The probability of exceeding capacity**

  An average of two independent requests arrives per minute, while a worker can handle four. Model the request count with a Poisson distribution. pdtrc(4, 2) directly computes the probability of more than four arrivals.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesPoissonCapacity:
      return: int
      run:
          double: overload := math\pdtrc(4 2.0)
          double: withinCapacity := math\pdtr(4 2.0)
          Standard\assert(math\fabs(overload - 0.05265301734371116) < 1e-12)
          Standard\assert(math\fabs(overload + withinCapacity - 1.0) < 1e-12)
          Standard\puts("overload probability = 0.0526530173")
          return: 0
  ```

  The overload probability is about 5.2653%. The cumulative probability of at most four requests completes the total to one.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.lm3&lang=en&ref=main#line-1)

- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L772)

  **Call shape [`lmx_cephes_pdtri`](../../docs/core_catalog/bindings/math.lm2#L772):**

  ```lm2
  math\cephes\pdtri(input_k input_y)
  ```

  **C implementation:** [pdtr.c:170 (pdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-170)

  Source: [lmx_cephes.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-122) · [LMX adapter: math.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-765) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a5ad1332305dd793).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L783)

  **Call shape [`lmx_cephes_smirnov`](../../docs/core_catalog/bindings/math.lm2#L783):**

  ```lm2
  math\cephes\smirnov(input_n input_e)
  ```

  **C implementation:** [kolmogorov.c:41 (smirnov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-41)

  Source: [lmx_cephes.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-133) · [LMX adapter: math.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-776) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_a81ee6f87fe5c0a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L805)

  **Call shape [`lmx_cephes_smirnovi`](../../docs/core_catalog/bindings/math.lm2#L805):**

  ```lm2
  math\cephes\smirnovi(input_n input_p)
  ```

  **C implementation:** [kolmogorov.c:118 (smirnovi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-118)

  Source: [lmx_cephes.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-134) · [LMX adapter: math.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-798) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_63f7fc0bed4fb38b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L761)

  **Call shape [`lmx_cephes_stdtr`](../../docs/core_catalog/bindings/math.lm2#L761):**

  ```lm2
  math\cephes\stdtr(input_k input_t)
  ```

  **C implementation:** [stdtr.c:100 (stdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=en#line-100)

  Source: [lmx_cephes.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-136) · [LMX adapter: math.lm2:754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-754) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_bf6f05ddc57f5e64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L750)

  **Call shape [`lmx_cephes_stdtri`](../../docs/core_catalog/bindings/math.lm2#L750):**

  ```lm2
  math\cephes\stdtri(input_k input_p)
  ```

  **C implementation:** [stdtr.c:187 (stdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=en#line-187)

  Source: [lmx_cephes.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-137) · [LMX adapter: math.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-743) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_e26c6f443f5d18d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-noise"></a>
## Procedural noise

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Three-dimensional noise coordinates. |
| `x_wrap`, `y_wrap`, `z_wrap` | Wrapping periods along the axes; 0 selects the default period. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Frequency/amplitude changes between octaves, octave count, ridge offset and seed. |
| `dx`, `dy`, `dz` | Destinations for coordinate derivatives of the noise. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L39758)

  **Call shape [`stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L39758):**

  ```lm2
  math\stb\stb_perlin_fbm_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
  ```

  **Implementation in header:** [stb_perlin.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-445) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743)

  Source: [stb_perlin.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-121) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743) · [stb_perlin.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-121) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f1c35c9c4e3f33b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L39788)

  **Call shape [`stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L39788):**

  ```lm2
  math\stb\stb_perlin_noise3(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap)
  ```

  **Implementation in header:** [stb_perlin.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-410) · [LMX adapter: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39773)

  Source: [stb_perlin.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-111) · [LMX adapter: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39773) · [stb_perlin.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-111) · [LMX adapter: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39773)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_43db81fc6c524cbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L39838)

  **Call shape [`stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L39838):**

  ```lm2
  math\stb\stb_perlin_noise3_derivatives(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed input_dx input_dy input_dz)
  ```

  **Implementation in header:** [stb_perlin.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-367) · [LMX adapter: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39815)

  Source: [stb_perlin.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-119) · [LMX adapter: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39815) · [stb_perlin.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-119) · [LMX adapter: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_31e77bc04acc5963).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L39810)

  **Call shape [`stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L39810):**

  ```lm2
  math\stb\stb_perlin_noise3_seed(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
  ```

  **Implementation in header:** [stb_perlin.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-415) · [LMX adapter: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39793)

  Source: [stb_perlin.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-117) · [LMX adapter: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39793) · [stb_perlin.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-117) · [LMX adapter: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39793)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1ce1760ce1111811).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L39860)

  **Call shape [`stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L39860):**

  ```lm2
  math\stb\stb_perlin_noise3_wrap_nonpow2(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
  ```

  **Implementation in header:** [stb_perlin.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-420) · [LMX adapter: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39843)

  Source: [stb_perlin.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-118) · [LMX adapter: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39843) · [stb_perlin.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-118) · [LMX adapter: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39843)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_83d6ee6775c718ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L39738)

  **Call shape [`stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L39738):**

  ```lm2
  math\stb\stb_perlin_ridge_noise3(input_x input_y input_z input_lacunarity input_gain input_offset input_octaves)
  ```

  **Implementation in header:** [stb_perlin.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-425) · [LMX adapter: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39721)

  Source: [stb_perlin.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-120) · [LMX adapter: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39721) · [stb_perlin.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-120) · [LMX adapter: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39721)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6193233e15f55521).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L39768)

  **Call shape [`stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L39768):**

  ```lm2
  math\stb\stb_perlin_turbulence_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
  ```

  <a id="worked-capi_8740dbae905613df"></a>
  **LMX example · `stb_perlin_turbulence_noise3`**

  Measure how far the result of `stb_perlin_turbulence_noise3` lies from `reference`.

  ```lm2
  float: observed := math\stb\stb_perlin_turbulence_noise3(x y z lacunarity gain octaves)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [stb_perlin.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-460) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743)

  Source: [stb_perlin.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-122) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743) · [stb_perlin.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-122) · [LMX adapter: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8740dbae905613df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `name`, `code` — Mathematical function name and error code for the Cephes diagnostic handler.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L922)

  **Call shape [`lmx_cephes_mtherr`](../../docs/core_catalog/bindings/math.lm2#L922):**

  ```lm2
  math\cephes\mtherr(input_name input_code)
  ```

  <a id="worked-capi_2a187df77e099022"></a>
  **LMX example · `lmx_cephes_mtherr`**

  Compare the result of `mtherr` with a reference value `expected` of the same type.

  ```lm2
  int: observed := math\cephes\mtherr(name code)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mtherr.c:77 (mtherr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fmtherr.c&lang=en#line-77)

  Source: [lmx_cephes.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-112) · [LMX adapter: math.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-915) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cephes.md#method-capi_2a187df77e099022).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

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
| `A [*: ()] B` | Outer product: the linked-axis list is explicitly empty. |
| `A [*: i:j] B` | Link axes i and j and sum over their shared coordinate. |
| `A [op i=j] B` | Retain the linked axes' shared coordinate in the result. |
| `A [op i*j] B` | Combine two independent coordinates into one axis. |
| `[+: axis:] A`, `[*: axis:] A` | Sum or product along the selected axis. |
| `[+: :] A` | Sum over all axes. |
| `[+: i:j] A`, `[*: i:j] A` | Sum or product along the diagonal of the selected axes. |
| `[*: i=j] A` | Select a diagonal without reduction. |
| `[*: -> axes] A` | Permute axes. |
| `A .(d)op B` | Pass the `depth` parameter to the operation. |
| `fuse(expression)` | Execute the expression through a selected supported fused-evaluation plan. |

Here `op` is the selected method and `axes` is a list of axis numbers. For standard Map, positive depth d traverses d outer axes; explicit 0 selects maximum depth. An absent modifier preserves the operation's default: `A * B` multiplies elements, while `A [*] B` multiplies matrices.

Axis indices start at zero. `[\]` requires A to be square and nonsingular; `[/]` requires that of B. Factorization, inverse-matrix and matrix-function methods belong to [`math\linear`](math-linear.en.md).

[Array operations](../LMX_semantics.en.md#array-operations) · [Full matrix contracts](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.en.md)

[All operator groups](../operators.en.md)
