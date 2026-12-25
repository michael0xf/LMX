# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number.fixed`.

In Q16.16, one unit is encoded as the integer `65536`: divide the encoding by `65536` to obtain its value. Use conversion operations for input and output and `fix16` arithmetic to retain that scale during calculations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12327) | Signed 16.16 fixed-point arithmetic. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Trigonometric functions](#purpose-trigonometry)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting

| Arguments | Meaning and use |
| --- | --- |
| `a`, `value` | Value to convert; Q16.16 stores the number multiplied by 65536. |
| `degrees`, `radians` | Angle in the indicated units, represented as Q16.16. |
| `buf`, `decimals` | Text buffer and number of fractional digits for formatting. |

- [`number.fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12416)

  **Call shape [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12416):**

  ```lm2
  number.fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  **Implementation in header:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12411)

  Source: [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12411)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_4ced96fa229099f7).

  <a id="reading-method-capi_4ced96fa229099f7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12348)

  **Call shape [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12348):**

  ```lm2
  number.fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  **Implementation in header:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12343)

  Source: [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b74335b08296221).

  <a id="reading-method-capi_0b74335b08296221"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12629)

  **Call shape [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12629):**

  ```lm2
  number.fixed\libfixmath\fix16_from_float(input_a)
  ```

  **Implementation in header:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12624)

  Source: [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12624)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cb945eb05321070c).

  <a id="reading-method-capi_cb945eb05321070c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12653)

  Conversion functions between fix16_t and float/integer. These are inlined to allow compiler to optimize away constant numbers

  **Call shape [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12653):**

  ```lm2
  number.fixed\libfixmath\fix16_from_int(input_a)
  ```

  <a id="worked-capi_cd4c00569622717f"></a>
  **LMX example · `fix16_from_int`**

  Collect the inputs of `fix16_from_int` in one method description.

  ```lm2
  ReadFix16FromInt:
      a :int
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_from_int(a)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12646)

  Source: [fix16.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-54) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12646) · [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12646)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cd4c00569622717f).

  <a id="reading-method-capi_cd4c00569622717f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12338)

  Convert string to a fix16_t value Ignores spaces at beginning and end. Returns fix16_overflow if value is too large or there were garbage characters.

  **Call shape [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12338):**

  ```lm2
  number.fixed\libfixmath\fix16_from_str(input_buf)
  ```

  **C implementation:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-76)

  Source: [fix16.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-240) · [LMX adapter: number.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12331) · [fix16.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-244) · [LMX adapter: number.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12331)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_98f8c7b426021d21).

  <a id="reading-method-capi_98f8c7b426021d21"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12545)

  **Call shape [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12545):**

  ```lm2
  number.fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  **Implementation in header:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  Source: [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b3b143c38652344).

  <a id="reading-method-capi_0b3b143c38652344"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12358)

  **Call shape [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12358):**

  ```lm2
  number.fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  **Implementation in header:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12353)

  Source: [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12353)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c269317eb1c9bd72).

  <a id="reading-method-capi_c269317eb1c9bd72"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12367)

  **Call shape [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12367):**

  ```lm2
  number.fixed\libfixmath\fix16_to_float(input_a)
  ```

  **Implementation in header:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12362)

  Source: [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12362)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1dd2bf772f44f74d).

  <a id="reading-method-capi_1dd2bf772f44f74d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12376)

  **Call shape [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12376):**

  ```lm2
  number.fixed\libfixmath\fix16_to_int(input_a)
  ```

  **Implementation in header:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12371)

  Source: [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_52b512171b319b92).

  <a id="reading-method-capi_52b512171b319b92"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12710)

  Convert fix16_t value to a string. Required buffer length for largest values is 13 bytes.

  **Call shape [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12710):**

  ```lm2
  number.fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  **C implementation:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-44)

  Source: [fix16.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-235) · [LMX adapter: number.lm2:12701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12701) · [fix16.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-238) · [LMX adapter: number.lm2:12701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12701)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1cde697f21d1a5fd).

  <a id="reading-method-capi_1cde697f21d1a5fd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="example-capi_1dd2bf772f44f74d"></a>
### LMX example · `fix16_to_float`

Q16.16 reserves 16 binary digits for the fractional part. Convert the raw integer 98304 to a floating-point value.

```lm2
DecodeFixed:
    return: float
    run:
        encoded :number.fixed\libfixmath\fix16_t 98304
        return: number.fixed\libfixmath\fix16_to_float(encoded)
```

Dividing by 65536 gives 1.5, the value returned by the conversion.

[`fix16_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1dd2bf772f44f74d) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

**Practical examples**

- [A vector length in fixed point](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#scenario-more_science_fixed_point_distance)

<a id="purpose-comparison"></a>
## Comparison and number classification

**Arguments:** `x`, `y`, `lo`, `hi` — Q16.16 values to compare; `lo`/`hi` specify clamp bounds.

- [`number.fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12596)

  **Call shape [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12596):**

  ```lm2
  number.fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  **Implementation in header:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12589)

  Source: [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12589)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bfe4e31e1a1a5f32).

  <a id="reading-method-capi_bfe4e31e1a1a5f32"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12606)

  **Call shape [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12606):**

  ```lm2
  number.fixed\libfixmath\fix16_max(input_x input_y)
  ```

  <a id="worked-capi_f1fe33966d5d494f"></a>
  **LMX example · `fix16_max`**

  Collect the inputs of `fix16_max` in one method description.

  ```lm2
  ReadFix16Max:
      x :number.fixed\libfixmath\fix16_t
      y :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_max(x y)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600)

  Source: [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f1fe33966d5d494f).

  <a id="reading-method-capi_f1fe33966d5d494f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12612)

  **Call shape [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12612):**

  ```lm2
  number.fixed\libfixmath\fix16_min(input_x input_y)
  ```

  **Implementation in header:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600)

  Source: [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_b5ca9808dbb2600b).

  <a id="reading-method-capi_b5ca9808dbb2600b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-arithmetic"></a>
## Arithmetic

Ordinary and saturating variants handle overflow differently. Choose according to whether the application needs an overflow indication or a result clamped to the representable boundary.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | `fix16_*` operands use Q16.16 and the result keeps that format. |
| `inFract` | `fix16_lerp8/16/32` weights use 8/16/32 fractional bits. In `fract32_*`, this is an unsigned 32-bit fraction. |
| `inVal` | In `fract32_smul/usmul`, an ordinary integer multiplied by the fraction; the result is also an integer. |
| `in` | In `fix_abs`, the signed representation whose unsigned magnitude is returned. |

- [`number.fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12557)

  Macro for defining fix16_t constant values. The functions above can't be used from e.g. global variable initializers, and their names are quite long also. This macro is useful for constants springled alongside code, e.g. F16(1.234).

  **Call shape [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12557):**

  ```lm2
  number.fixed\libfixmath\fix16_abs(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the argument is evaluated multiple times, and also otherwise
  you should only use this for constant values. For runtime-conversions,
  use the functions above.

  </details>

  **Implementation in header:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  Source: [fix16.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-95) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549) · [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f581149da0d44ac4).

  <a id="reading-method-capi_f581149da0d44ac4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12388)

  Subtraction and addition with overflow detection. The versions without overflow detection are inlined in the header.

  **Call shape [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12388):**

  ```lm2
  number.fixed\libfixmath\fix16_add(input_a input_b)
  ```

  **C implementation:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-9)

  **Implementation in header:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-122) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  Source: [fix16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-5) · [fix16.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-127) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_be05e5e850bf4240).

  <a id="reading-method-capi_be05e5e850bf4240"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12455)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12455):**

  ```lm2
  number.fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Alternative 32-bit implementation of fix16_div. Fastest on e.g. Atmel AVR.
  This does the division manually, and is therefore good for processors that
  do not have hardware division.

  </details>

  **C implementation — source variants:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-379)

  Source: [fix16.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-374) · [fix16.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-140) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12448)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_472d068a83364174).

  <a id="reading-method-capi_472d068a83364174"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Call shape [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-510)

  Source: [fix16.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-163) · [LMX adapter: number.lm2:12658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12658)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_55ece7578072760e).

  <a id="reading-method-capi_55ece7578072760e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12681)

  **Call shape [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12681):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-518)

  Source: [fix16.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-164) · [LMX adapter: number.lm2:12672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12672)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5dcf640c7bc03370).

  <a id="reading-method-capi_5dcf640c7bc03370"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12696)

  Returns the linear interpolation: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Call shape [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12696):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-502)

  Source: [fix16.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-160) · [LMX adapter: number.lm2:12686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12686) · [fix16.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-162) · [LMX adapter: number.lm2:12686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12686)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6a73e0cff94b57dd).

  <a id="reading-method-capi_6a73e0cff94b57dd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number.fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  **C implementation:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-475)

  Source: [fix16.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-154) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600) · [fix16.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-156) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12600)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_498a72045e026dfe).

  <a id="reading-method-capi_498a72045e026dfe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12462)

  Multiplies the two given fix16_t's and returns the result.

  **Call shape [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12462):**

  ```lm2
  number.fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  **C implementation — source variants:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-177)

  Source: [fix16.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-136) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12448) · [fix16.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-138) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12448)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_dd1cc40a9a41698c).

  <a id="reading-method-capi_dd1cc40a9a41698c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12395)

  Saturating arithmetic

  **Call shape [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12395):**

  ```lm2
  number.fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  **C implementation:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-40)

  Source: [fix16.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-39) · [fix16.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-130) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_42c3fc7a50803630).

  <a id="reading-method-capi_42c3fc7a50803630"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12469)

  Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.

  **Call shape [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12469):**

  ```lm2
  number.fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Wrapper around fix16_div to add saturating arithmetic.

  </details>

  **C implementation:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-459)

  Source: [fix16.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-458) · [fix16.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-149) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12448)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3767905c9b5ab296).

  <a id="reading-method-capi_3767905c9b5ab296"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12476)

  Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.

  **Call shape [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12476):**

  ```lm2
  number.fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Wrapper around fix16_mul to add saturating arithmetic.

  </details>

  **C implementation:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-258)

  Source: [fix16.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-257) · [fix16.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-145) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12448)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_18cdc5209b5d00e9).

  <a id="reading-method-capi_18cdc5209b5d00e9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12585)

  Returns the square of the given fix16_t.

  **Call shape [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12585):**

  ```lm2
  number.fixed\libfixmath\fix16_sq(input_x)
  ```

  <a id="worked-capi_0516cccff336be1e"></a>
  **LMX example · `fix16_sq`**

  Collect the inputs of `fix16_sq` in one method description.

  ```lm2
  ReadFix16Sq:
      x :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_sq(x)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  Source: [fix16.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-214) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549) · [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0516cccff336be1e).

  <a id="reading-method-capi_0516cccff336be1e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12401)

  **Call shape [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12401):**

  ```lm2
  number.fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  **C implementation:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-51)

  Source: [fix16.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-132) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c0e4bdc947968493).

  <a id="reading-method-capi_c0e4bdc947968493"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12407)

  **Call shape [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12407):**

  ```lm2
  number.fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  **C implementation:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-25)

  **Implementation in header:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-123) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  Source: [fix16.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-128) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0844185161ffa34f).

  <a id="reading-method-capi_0844185161ffa34f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12536)

  **Call shape [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12536):**

  ```lm2
  number.fixed\libfixmath\fix_abs(input_in)
  ```

  **Implementation in header:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

  Source: [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1a4383b698cc066d).

  <a id="reading-method-capi_1a4383b698cc066d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12641)

  Inverts the given fraction, swapping the numerator and the denominator.

  **Call shape [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12641):**

  ```lm2
  number.fixed\libfixmath\fract32_invert(input_inFract)
  ```

  **C implementation:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-27)

  Source: [fract32.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-24) · [LMX adapter: number.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12634) · [fract32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-26) · [LMX adapter: number.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12634)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2ba7596543c72b46).

  <a id="reading-method-capi_2ba7596543c72b46"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12725)

  Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.

  **Call shape [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12725):**

  ```lm2
  number.fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  **C implementation:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-36)

  Source: [fract32.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-33) · [LMX adapter: number.lm2:12715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12715) · [fract32.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-35) · [LMX adapter: number.lm2:12715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12715)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c700a5e255bdb3df).

  <a id="reading-method-capi_c700a5e255bdb3df"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12740)

  Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

  **Call shape [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12740):**

  ```lm2
  number.fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  **C implementation:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-32)

  Source: [fract32.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-29) · [LMX adapter: number.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12730) · [fract32.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-31) · [LMX adapter: number.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12730)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3bb07d635308c741).

  <a id="reading-method-capi_3bb07d635308c741"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `inVal` — Unsigned integer for `uint32_log2`; the result is the integer part of its base-2 logarithm.

- [`number.fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12763)

  Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

  **Call shape [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12763):**

  ```lm2
  number.fixed\libfixmath\uint32_log2(input_inVal)
  ```

  <a id="worked-capi_f94f26a077d4e61b"></a>
  **LMX example · `uint32_log2`**

  Compare the result of `uint32_log2` with a reference value `expected` of the same type.

  ```lm2
  observed :uint32_t number.fixed\libfixmath\uint32_log2(inVal)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=en#line-5)

  Source: [uint32.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-15) · [LMX adapter: number.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12757) · [uint32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-17) · [LMX adapter: number.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12757)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f94f26a077d4e61b).

  <a id="reading-method-capi_f94f26a077d4e61b"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `x` — Q16.16 value; floor/ceil return an integer value still encoded as Q16.16.

- [`number.fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12562)

  **Call shape [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12562):**

  ```lm2
  number.fixed\libfixmath\fix16_ceil(input_x)
  ```

  <a id="worked-capi_5c0074ee8322ff16"></a>
  **LMX example · `fix16_ceil`**

  Collect the inputs of `fix16_ceil` in one method description.

  ```lm2
  ReadFix16Ceil:
      x :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_ceil(x)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  Source: [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5c0074ee8322ff16).

  <a id="reading-method-capi_5c0074ee8322ff16"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12567)

  **Call shape [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12567):**

  ```lm2
  number.fixed\libfixmath\fix16_floor(input_x)
  ```

  **Implementation in header:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  Source: [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c3a4ffc35ab3cc8a).

  <a id="reading-method-capi_c3a4ffc35ab3cc8a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `inAngle` | Angle in radians, represented as Q16.16. |
| `inValue`, `inX`, `inY` | Inverse-trigonometric input or atan2 coordinates; the result is radians in Q16.16. |

- [`number.fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12486)

  Returns the arccosine of the given fix16_t.

  **Call shape [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12486):**

  ```lm2
  number.fixed\libfixmath\fix16_acos(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-156)

  Source: [fix16.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-188) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480) · [fix16.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-190) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6054a6a29935a63c).

  <a id="reading-method-capi_6054a6a29935a63c"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12492)

  Returns the arcsine of the given fix16_t.

  **Call shape [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12492):**

  ```lm2
  number.fixed\libfixmath\fix16_asin(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-134)

  Source: [fix16.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-184) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480) · [fix16.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-186) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_30833f9368e6b123).

  <a id="reading-method-capi_30833f9368e6b123"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12498)

  Returns the arctangent of the given fix16_t.

  **Call shape [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12498):**

  ```lm2
  number.fixed\libfixmath\fix16_atan(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-230)

  Source: [fix16.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-192) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480) · [fix16.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-194) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2eb2d97760baedd6).

  <a id="reading-method-capi_2eb2d97760baedd6"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12527)

  Returns the arctangent of inY/inX.

  **Call shape [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12527):**

  ```lm2
  number.fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  **C implementation:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-161)

  Source: [fix16.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-196) · [LMX adapter: number.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12520) · [fix16.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-198) · [LMX adapter: number.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12520)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_faa89674796e4407).

  <a id="reading-method-capi_faa89674796e4407"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12426)

  Returns the cosine of the given fix16_t.

  **Call shape [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12426):**

  ```lm2
  number.fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  <a id="worked-capi_f2280b5d9af141f7"></a>
  **LMX example · `fix16_cos`**

  Collect the inputs of `fix16_cos` in one method description.

  ```lm2
  ReadFix16Cos:
      inAngle :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_cos(inAngle)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **C implementation:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-118)

  Source: [fix16.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-176) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420) · [fix16.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-178) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f2280b5d9af141f7).

  <a id="reading-method-capi_f2280b5d9af141f7"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12432)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12432):**

  ```lm2
  number.fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-56)

  Source: [fix16.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-172) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420) · [fix16.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-174) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_fec4d45ce59e88c5).

  <a id="reading-method-capi_fec4d45ce59e88c5"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12438)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12438):**

  ```lm2
  number.fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-23)

  Source: [fix16.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-168) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420) · [fix16.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-170) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e120abc61c965d4c).

  <a id="reading-method-capi_e120abc61c965d4c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12444)

  Returns the tangent of the given fix16_t.

  **Call shape [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12444):**

  ```lm2
  number.fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-125)

  Source: [fix16.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-180) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420) · [fix16.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-182) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_8627d20720866ff6).

  <a id="reading-method-capi_8627d20720866ff6"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

**Arguments:** `inValue`, `x` — Q16.16 input to exp/log/sqrt; result uses the same format.

- [`number.fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12504)

  Returns the exponent (e^) of the given fix16_t.

  **Call shape [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12504):**

  ```lm2
  number.fixed\libfixmath\fix16_exp(input_inValue)
  ```

  <a id="worked-capi_e5be00fd202178d4"></a>
  **LMX example · `fix16_exp`**

  Collect the inputs of `fix16_exp` in one method description.

  ```lm2
  ReadFix16Exp:
      inValue :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_exp(inValue)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **C implementation:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-17)

  Source: [fix16.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-219) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480) · [fix16.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-221) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e5be00fd202178d4).

  <a id="reading-method-capi_e5be00fd202178d4"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12510)

  Returns the natural logarithm of the given fix16_t.

  **Call shape [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12510):**

  ```lm2
  number.fixed\libfixmath\fix16_log(input_inValue)
  ```

  **C implementation:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-73)

  Source: [fix16.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-223) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480) · [fix16.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-225) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bd92956fb2a056d2).

  <a id="reading-method-capi_bd92956fb2a056d2"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12573)

  Returns the base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12573):**

  ```lm2
  number.fixed\libfixmath\fix16_log2(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calculates the log base 2 of input.
  Note that negative inputs are invalid! (will return fix16_overflow, since there are no exceptions)

  i.e. 2 to the power output = input.
  It's equivalent to the log or ln functions, except it uses base 2 instead of base 10 or base e.
  This is useful as binary things like this are easy for binary devices, like modern microprocessros, to calculate.

  This can be used as a helper function to calculate powers with non-integer powers and/or bases.

  </details>

  **C implementation:** [fix16_exp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-177)

  Source: [fix16_exp.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-167) · [fix16.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-227) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_ea6f20bd7953971d).

  <a id="reading-method-capi_ea6f20bd7953971d"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12579)

  Returns the saturated base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12579):**

  ```lm2
  number.fixed\libfixmath\fix16_slog2(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a wrapper for fix16_log2 which implements saturation arithmetic.

  </details>

  **C implementation:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-204)

  Source: [fix16_exp.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-201) · [fix16.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-231) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12549)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5ead741d9d33ef88).

  <a id="reading-method-capi_5ead741d9d33ef88"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12516)

  Returns the square root of the given fix16_t.

  **Call shape [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12516):**

  ```lm2
  number.fixed\libfixmath\fix16_sqrt(input_inValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The square root algorithm is quite directly from
  http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29
  An important difference is that it is split to two parts
  in order to use only 32-bit operations.

  Note that for negative numbers we return -sqrt(-inValue).
  Not sure if someone relies on this behaviour, but not going
  to break it for now. It doesn't slow the code much overall.

  </details>

  **C implementation:** [fix16_sqrt.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-12)

  Source: [fix16_sqrt.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-3) · [fix16.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-210) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_160cee2b171c190d).

  <a id="reading-method-capi_160cee2b171c190d"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

  <a id="scenario-more_science_fixed_point_distance"></a>
  **A vector length in fixed point**

  Store vector coordinates 3 and 4 in Q16.16 format, with 16 bits each for the integer and fractional parts. Compute the squared length and take its square root.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  FixedPointDistance:
      return: int
      run:
          number.fixed\libfixmath\fix16_t:
              x := number.fixed\fix16_from_int(3)
              y := number.fixed\fix16_from_int(4)
              squared := number.fixed\fix16_add(number.fixed\fix16_mul(x x) number.fixed\fix16_mul(y y))
              length := number.fixed\fix16_sqrt(squared)
          standard.assert(number.fixed\fix16_to_float(length) = 5.0)
          standard.puts("Q16.16 vector length = 5")
          return: 0
  ```

  These inputs produce length 5 exactly. The calculation uses fixed-point operations; conversion to float is used only to check the result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=en&ref=main#line-1)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `inNumerator`, `inDenominator` — Unsigned numerator and denominator; `fract32_create` encodes their ratio as a 32-bit fraction.

- [`number.fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12753)

  Creates a fraction using unsigned integers.

  **Result:** a fraction using the given numerator and denominator

  **Call shape [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12753):**

  ```lm2
  number.fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  <a id="worked-capi_618bdcb3cef9e74d"></a>
  **LMX example · `fract32_create`**

  Collect the inputs of `fract32_create` in one method description.

  ```lm2
  ReadFract32Create:
      uint32_t: inNumerator inDenominator
      return: number.fixed\libfixmath\fract32_t
      run:
          return: number.fixed\libfixmath\fract32_create(inNumerator inDenominator)
  ```

  Calling `run` yields a `fract32_t` value that another method of the same input type can receive.

  **C implementation:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-5)

  Source: [fract32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-17) · [LMX adapter: number.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12745) · [fract32.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-22) · [LMX adapter: number.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12745)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_618bdcb3cef9e74d).

  <a id="reading-method-capi_618bdcb3cef9e74d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

[All operator groups](../operators.en.md)
