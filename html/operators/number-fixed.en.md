# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\fixed`.

In Q16.16, one unit is encoded as the integer `65536`: divide the encoding by `65536` to obtain its value. Use conversion operations for input and output and `fix16` arithmetic to retain that scale during calculations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12437) | Signed 16.16 fixed-point arithmetic. |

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

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12536)

  **Call shape [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12536):**

  ```lm2
  number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  **Implementation in header:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

  Source: [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_4ced96fa229099f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:205 (libfixmath: fix16_deg_to_rad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12457)

  **Call shape [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12457):**

  ```lm2
  number\fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  **Implementation in header:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)

  Source: [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b74335b08296221).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:85 (libfixmath: fix16_from_dbl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)

- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12754)

  **Call shape [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12754):**

  ```lm2
  number\fixed\libfixmath\fix16_from_float(input_a)
  ```

  **Implementation in header:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)

  Source: [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cb945eb05321070c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:76 (libfixmath: fix16_from_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)

- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12788)

  Conversion functions between fix16_t and float/integer. These are inlined to allow compiler to optimize away constant numbers

  **Call shape [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12788):**

  ```lm2
  number\fixed\libfixmath\fix16_from_int(input_a)
  ```

  <a id="worked-capi_cd4c00569622717f"></a>
  **LMX example · `fix16_from_int`**

  Collect the inputs of `fix16_from_int` in one method description.

  ```lm2
  ReadFix16FromInt:
      int: a
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_from_int(a)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)

  Source: [fix16.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-54) · [LMX adapter: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781) · [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cd4c00569622717f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:57 (libfixmath: fix16_from_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)

- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12447)

  Convert string to a fix16_t value Ignores spaces at beginning and end. Returns fix16_overflow if value is too large or there were garbage characters.

  **Call shape [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12447):**

  ```lm2
  number\fixed\libfixmath\fix16_from_str(input_buf)
  ```

  **C implementation:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-76)

  Source: [fix16.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-240) · [LMX adapter: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440) · [fix16.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-244) · [LMX adapter: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_98f8c7b426021d21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:244 (libfixmath: fix16_from_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-244) · [LMX adapter: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440)

- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Call shape [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  **Implementation in header:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)

  Source: [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b3b143c38652344).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:201 (libfixmath: fix16_rad_to_deg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)

- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12477)

  **Call shape [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12477):**

  ```lm2
  number\fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  **Implementation in header:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)

  Source: [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c269317eb1c9bd72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:59 (libfixmath: fix16_to_dbl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)

- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12486)

  **Call shape [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12486):**

  ```lm2
  number\fixed\libfixmath\fix16_to_float(input_a)
  ```

  **Implementation in header:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)

  Source: [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1dd2bf772f44f74d).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:58 (libfixmath: fix16_to_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)

- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12495)

  **Call shape [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12495):**

  ```lm2
  number\fixed\libfixmath\fix16_to_int(input_a)
  ```

  **Implementation in header:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)

  Source: [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_52b512171b319b92).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:61 (libfixmath: fix16_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)

- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12848)

  Convert fix16_t value to a string. Required buffer length for largest values is 13 bytes.

  **Call shape [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12848):**

  ```lm2
  number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  **C implementation:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-44)

  Source: [fix16.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-235) · [LMX adapter: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839) · [fix16.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-238) · [LMX adapter: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1cde697f21d1a5fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:238 (libfixmath: fix16_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-238) · [LMX adapter: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839)

<a id="example-capi_1dd2bf772f44f74d"></a>
### LMX example · `fix16_to_float`

Q16.16 reserves 16 binary digits for the fractional part. Convert the raw integer 98304 to a floating-point value.

```lm2
DecodeFixed:
    return: float
    run:
        number\fixed\libfixmath\fix16_t: encoded := 98304
        return: number\fixed\libfixmath\fix16_to_float(encoded)
```

Dividing by 65536 gives 1.5, the value returned by the conversion.

[`fix16_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1dd2bf772f44f74d) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

**Practical examples**

- [A vector length in fixed point](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#scenario-more_science_fixed_point_distance)

<a id="purpose-comparison"></a>
## Comparison and number classification

**Arguments:** `x`, `y`, `lo`, `hi` — Q16.16 values to compare; `lo`/`hi` specify clamp bounds.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12720)

  **Call shape [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12720):**

  ```lm2
  number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  **Implementation in header:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)

  Source: [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bfe4e31e1a1a5f32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:116 (libfixmath: fix16_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)

- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12731)

  **Call shape [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12731):**

  ```lm2
  number\fixed\libfixmath\fix16_max(input_x input_y)
  ```

  <a id="worked-capi_f1fe33966d5d494f"></a>
  **LMX example · `fix16_max`**

  Collect the inputs of `fix16_max` in one method description.

  ```lm2
  ReadFix16Max:
      number\fixed\libfixmath\fix16_t: x
      number\fixed\libfixmath\fix16_t: y
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_max(x y)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

  Source: [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f1fe33966d5d494f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:114 (libfixmath: fix16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12737)

  **Call shape [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12737):**

  ```lm2
  number\fixed\libfixmath\fix16_min(input_x input_y)
  ```

  **Implementation in header:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

  Source: [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_b5ca9808dbb2600b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:112 (libfixmath: fix16_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

<a id="purpose-arithmetic"></a>
## Arithmetic

Ordinary and saturating variants handle overflow differently. Choose according to whether the application needs an overflow indication or a result clamped to the representable boundary.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | `fix16_*` operands use Q16.16 and the result keeps that format. |
| `inFract` | `fix16_lerp8/16/32` weights use 8/16/32 fractional bits. In `fract32_*`, this is an unsigned 32-bit fraction. |
| `inVal` | In `fract32_smul/usmul`, an ordinary integer multiplied by the fraction; the result is also an integer. |
| `in` | In `fix_abs`, the signed representation whose unsigned magnitude is returned. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12679)

  Macro for defining fix16_t constant values. The functions above can't be used from e.g. global variable initializers, and their names are quite long also. This macro is useful for constants springled alongside code, e.g. F16(1.234).

  **Call shape [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12679):**

  ```lm2
  number\fixed\libfixmath\fix16_abs(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the argument is evaluated multiple times, and also otherwise
  you should only use this for constant values. For runtime-conversions,
  use the functions above.

  </details>

  **Implementation in header:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  Source: [fix16.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-95) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f581149da0d44ac4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:106 (libfixmath: fix16_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12508)

  Subtraction and addition with overflow detection. The versions without overflow detection are inlined in the header.

  **Call shape [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12508):**

  ```lm2
  number\fixed\libfixmath\fix16_add(input_a input_b)
  ```

  **C implementation:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-9)

  **Implementation in header:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-122) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  Source: [fix16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-5) · [fix16.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-127) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_be05e5e850bf4240).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:127 (libfixmath: fix16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-127) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12576)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12576):**

  ```lm2
  number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Alternative 32-bit implementation of fix16_div. Fastest on e.g. Atmel AVR.
  This does the division manually, and is therefore good for processors that
  do not have hardware division.

  </details>

  **C implementation — source variants:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-379)

  Source: [fix16.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-374) · [fix16.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-140) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_472d068a83364174).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:142 (libfixmath: fix16_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-142) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12803)

  **Call shape [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12803):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-510)

  Source: [fix16.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-163) · [LMX adapter: number.lm2:12793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12793)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_55ece7578072760e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:163 (libfixmath: fix16_lerp16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-163) · [LMX adapter: number.lm2:12793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12793)

- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12818)

  **Call shape [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12818):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-518)

  Source: [fix16.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-164) · [LMX adapter: number.lm2:12808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12808)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5dcf640c7bc03370).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:164 (libfixmath: fix16_lerp32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-164) · [LMX adapter: number.lm2:12808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12808)

- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12834)

  Returns the linear interpolation: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Call shape [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12834):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  **C implementation:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-502)

  Source: [fix16.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-160) · [LMX adapter: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823) · [fix16.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-162) · [LMX adapter: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6a73e0cff94b57dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:162 (libfixmath: fix16_lerp8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-162) · [LMX adapter: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823)

- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12744)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12744):**

  ```lm2
  number\fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  **C implementation:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-475)

  Source: [fix16.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-154) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724) · [fix16.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-156) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_498a72045e026dfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:156 (libfixmath: fix16_mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-156) · [LMX adapter: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12583)

  Multiplies the two given fix16_t's and returns the result.

  **Call shape [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12583):**

  ```lm2
  number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  **C implementation — source variants:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-177)

  Source: [fix16.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-136) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568) · [fix16.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-138) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_dd1cc40a9a41698c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:138 (libfixmath: fix16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-138) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12515)

  Saturating arithmetic

  **Call shape [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12515):**

  ```lm2
  number\fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  **C implementation:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-40)

  Source: [fix16.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-39) · [fix16.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-130) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_42c3fc7a50803630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:131 (libfixmath: fix16_sadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-131) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12590)

  Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.

  **Call shape [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12590):**

  ```lm2
  number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Wrapper around fix16_div to add saturating arithmetic.

  </details>

  **C implementation:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-459)

  Source: [fix16.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-458) · [fix16.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-149) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3767905c9b5ab296).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:151 (libfixmath: fix16_sdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-151) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12597)

  Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.

  **Call shape [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12597):**

  ```lm2
  number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Wrapper around fix16_mul to add saturating arithmetic.

  </details>

  **C implementation:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-258)

  Source: [fix16.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-257) · [fix16.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-145) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_18cdc5209b5d00e9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:147 (libfixmath: fix16_smul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-147) · [LMX adapter: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12707)

  Returns the square of the given fix16_t.

  **Call shape [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12707):**

  ```lm2
  number\fixed\libfixmath\fix16_sq(input_x)
  ```

  <a id="worked-capi_0516cccff336be1e"></a>
  **LMX example · `fix16_sq`**

  Collect the inputs of `fix16_sq` in one method description.

  ```lm2
  ReadFix16Sq:
      number\fixed\libfixmath\fix16_t: x
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_sq(x)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  Source: [fix16.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-214) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0516cccff336be1e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:216 (libfixmath: fix16_sq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12521)

  **Call shape [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12521):**

  ```lm2
  number\fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  **C implementation:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-51)

  Source: [fix16.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-132) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c0e4bdc947968493).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:132 (libfixmath: fix16_ssub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-132) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12527)

  **Call shape [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12527):**

  ```lm2
  number\fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  **C implementation:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-25)

  **Implementation in header:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-123) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  Source: [fix16.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-128) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0844185161ffa34f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:128 (libfixmath: fix16_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-128) · [LMX adapter: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12658)

  **Call shape [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12658):**

  ```lm2
  number\fixed\libfixmath\fix_abs(input_in)
  ```

  **Implementation in header:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)

  Source: [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1a4383b698cc066d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:246 (libfixmath: fix_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)

- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12776)

  Inverts the given fraction, swapping the numerator and the denominator.

  **Call shape [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12776):**

  ```lm2
  number\fixed\libfixmath\fract32_invert(input_inFract)
  ```

  **C implementation:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-27)

  Source: [fract32.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-24) · [LMX adapter: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769) · [fract32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-26) · [LMX adapter: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2ba7596543c72b46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:26 (libfixmath: fract32_invert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-26) · [LMX adapter: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769)

- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12863)

  Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.

  **Call shape [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12863):**

  ```lm2
  number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  **C implementation:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-36)

  Source: [fract32.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-33) · [LMX adapter: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853) · [fract32.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-35) · [LMX adapter: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c700a5e255bdb3df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:35 (libfixmath: fract32_smul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-35) · [LMX adapter: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853)

- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12878)

  Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

  **Call shape [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12878):**

  ```lm2
  number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  **C implementation:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-32)

  Source: [fract32.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-29) · [LMX adapter: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868) · [fract32.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-31) · [LMX adapter: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3bb07d635308c741).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:31 (libfixmath: fract32_usmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-31) · [LMX adapter: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868)

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `inVal` — Unsigned integer for `uint32_log2`; the result is the integer part of its base-2 logarithm.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12902)

  Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

  **Call shape [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12902):**

  ```lm2
  number\fixed\libfixmath\uint32_log2(input_inVal)
  ```

  <a id="worked-capi_f94f26a077d4e61b"></a>
  **LMX example · `uint32_log2`**

  Compare the result of `uint32_log2` with a reference value `expected` of the same type.

  ```lm2
  uint32_t: observed := number\fixed\libfixmath\uint32_log2(inVal)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=en#line-5)

  Source: [uint32.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-15) · [LMX adapter: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896) · [uint32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-17) · [LMX adapter: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f94f26a077d4e61b).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: uint32.h:17 (libfixmath: uint32_log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-17) · [LMX adapter: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896)

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `x` — Q16.16 value; floor/ceil return an integer value still encoded as Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12684)

  **Call shape [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12684):**

  ```lm2
  number\fixed\libfixmath\fix16_ceil(input_x)
  ```

  <a id="worked-capi_5c0074ee8322ff16"></a>
  **LMX example · `fix16_ceil`**

  Collect the inputs of `fix16_ceil` in one method description.

  ```lm2
  ReadFix16Ceil:
      number\fixed\libfixmath\fix16_t: x
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_ceil(x)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **Implementation in header:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  Source: [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5c0074ee8322ff16).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:110 (libfixmath: fix16_ceil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12689)

  **Call shape [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12689):**

  ```lm2
  number\fixed\libfixmath\fix16_floor(input_x)
  ```

  **Implementation in header:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  Source: [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c3a4ffc35ab3cc8a).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:108 (libfixmath: fix16_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `inAngle` | Angle in radians, represented as Q16.16. |
| `inValue`, `inX`, `inY` | Inverse-trigonometric input or atan2 coordinates; the result is radians in Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12607)

  Returns the arccosine of the given fix16_t.

  **Call shape [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12607):**

  ```lm2
  number\fixed\libfixmath\fix16_acos(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-156)

  Source: [fix16.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-188) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-190) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6054a6a29935a63c).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:190 (libfixmath: fix16_acos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-190) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12613)

  Returns the arcsine of the given fix16_t.

  **Call shape [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12613):**

  ```lm2
  number\fixed\libfixmath\fix16_asin(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-134)

  Source: [fix16.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-184) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-186) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_30833f9368e6b123).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:186 (libfixmath: fix16_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-186) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Returns the arctangent of the given fix16_t.

  **Call shape [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number\fixed\libfixmath\fix16_atan(input_inValue)
  ```

  **C implementation:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-230)

  Source: [fix16.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-192) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-194) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2eb2d97760baedd6).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:194 (libfixmath: fix16_atan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-194) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12649)

  Returns the arctangent of inY/inX.

  **Call shape [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12649):**

  ```lm2
  number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  **C implementation:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-161)

  Source: [fix16.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-196) · [LMX adapter: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641) · [fix16.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-198) · [LMX adapter: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_faa89674796e4407).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:198 (libfixmath: fix16_atan2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-198) · [LMX adapter: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641)

- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12546)

  Returns the cosine of the given fix16_t.

  **Call shape [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12546):**

  ```lm2
  number\fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  <a id="worked-capi_f2280b5d9af141f7"></a>
  **LMX example · `fix16_cos`**

  Collect the inputs of `fix16_cos` in one method description.

  ```lm2
  ReadFix16Cos:
      number\fixed\libfixmath\fix16_t: inAngle
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_cos(inAngle)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **C implementation:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-118)

  Source: [fix16.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-176) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-178) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f2280b5d9af141f7).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:178 (libfixmath: fix16_cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-178) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12552)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12552):**

  ```lm2
  number\fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-56)

  Source: [fix16.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-172) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-174) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_fec4d45ce59e88c5).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:174 (libfixmath: fix16_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-174) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12558)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12558):**

  ```lm2
  number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-23)

  Source: [fix16.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-168) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-170) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e120abc61c965d4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:170 (libfixmath: fix16_sin_parabola)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-170) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12564)

  Returns the tangent of the given fix16_t.

  **Call shape [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12564):**

  ```lm2
  number\fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  **C implementation:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-125)

  Source: [fix16.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-180) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-182) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_8627d20720866ff6).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:182 (libfixmath: fix16_tan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-182) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

**Arguments:** `inValue`, `x` — Q16.16 input to exp/log/sqrt; result uses the same format.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12625)

  Returns the exponent (e^) of the given fix16_t.

  **Call shape [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12625):**

  ```lm2
  number\fixed\libfixmath\fix16_exp(input_inValue)
  ```

  <a id="worked-capi_e5be00fd202178d4"></a>
  **LMX example · `fix16_exp`**

  Collect the inputs of `fix16_exp` in one method description.

  ```lm2
  ReadFix16Exp:
      number\fixed\libfixmath\fix16_t: inValue
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_exp(inValue)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **C implementation:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-17)

  Source: [fix16.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-219) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-221) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e5be00fd202178d4).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:221 (libfixmath: fix16_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-221) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12631)

  Returns the natural logarithm of the given fix16_t.

  **Call shape [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12631):**

  ```lm2
  number\fixed\libfixmath\fix16_log(input_inValue)
  ```

  **C implementation:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-73)

  Source: [fix16.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-223) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-225) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bd92956fb2a056d2).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:225 (libfixmath: fix16_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-225) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12695)

  Returns the base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12695):**

  ```lm2
  number\fixed\libfixmath\fix16_log2(input_x)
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

  Source: [fix16_exp.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-167) · [fix16.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-227) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_ea6f20bd7953971d).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:229 (libfixmath: fix16_log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-229) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12701)

  Returns the saturated base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12701):**

  ```lm2
  number\fixed\libfixmath\fix16_slog2(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a wrapper for fix16_log2 which implements saturation arithmetic.

  </details>

  **C implementation:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-204)

  Source: [fix16_exp.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-201) · [fix16.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-231) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5ead741d9d33ef88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:233 (libfixmath: fix16_slog2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-233) · [LMX adapter: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12637)

  Returns the square root of the given fix16_t.

  **Call shape [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12637):**

  ```lm2
  number\fixed\libfixmath\fix16_sqrt(input_inValue)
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

  Source: [fix16_sqrt.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-3) · [fix16.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-210) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_160cee2b171c190d).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:212 (libfixmath: fix16_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-212) · [LMX adapter: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

  <a id="scenario-more_science_fixed_point_distance"></a>
  **A vector length in fixed point**

  Store vector coordinates 3 and 4 in Q16.16 format, with 16 bits each for the integer and fractional parts. Compute the squared length and take its square root.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  FixedPointDistance:
      return: int
      run:
          number\fixed\libfixmath\fix16_t: x := number\fixed\fix16_from_int(3)
          number\fixed\libfixmath\fix16_t: y := number\fixed\fix16_from_int(4)
          number\fixed\libfixmath\fix16_t: squared := number\fixed\fix16_add(number\fixed\fix16_mul(x x) number\fixed\fix16_mul(y y))
          number\fixed\libfixmath\fix16_t: length := number\fixed\fix16_sqrt(squared)
          Standard\assert(number\fixed\fix16_to_float(length) = 5.0)
          Standard\puts("Q16.16 vector length = 5")
          return: 0
  ```

  These inputs produce length 5 exactly. The calculation uses fixed-point operations; conversion to float is used only to check the result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=en&ref=main#line-1)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `inNumerator`, `inDenominator` — Unsigned numerator and denominator; `fract32_create` encodes their ratio as a 32-bit fraction.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12892)

  Creates a fraction using unsigned integers.

  **Result:** a fraction using the given numerator and denominator

  **Call shape [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12892):**

  ```lm2
  number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  <a id="worked-capi_618bdcb3cef9e74d"></a>
  **LMX example · `fract32_create`**

  Collect the inputs of `fract32_create` in one method description.

  ```lm2
  ReadFract32Create:
      uint32_t: inNumerator
      uint32_t: inDenominator
      return: number\fixed\libfixmath\fract32_t
      run:
          return: number\fixed\libfixmath\fract32_create(inNumerator inDenominator)
  ```

  Calling `run` yields a `fract32_t` value that another method of the same input type can receive.

  **C implementation:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-5)

  Source: [fract32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-17) · [LMX adapter: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883) · [fract32.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-22) · [LMX adapter: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_618bdcb3cef9e74d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:22 (libfixmath: fract32_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-22) · [LMX adapter: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883)

[All operator groups](../operators.en.md)
