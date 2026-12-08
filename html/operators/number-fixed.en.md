# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\fixed`.

In Q16.16, one unit is encoded as the integer `65536`: divide the encoding by `65536` to obtain its value. Use conversion operations for input and output and `fix16` arithmetic to retain that scale during calculations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12184) | Signed 16.16 fixed-point arithmetic. |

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

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12283)

  **Call shape [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12283):**

  ```lm2
  number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205)

  Source: [fix16.h:205](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_4ced96fa229099f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_deg_to_rad](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12204)

  **Call shape [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12204):**

  ```lm2
  number\fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85)

  Source: [fix16.h:85](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b74335b08296221).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12501)

  **Call shape [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12501):**

  ```lm2
  number\fixed\libfixmath\fix16_from_float(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76)

  Source: [fix16.h:76](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cb945eb05321070c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12534)

  Conversion functions between fix16_t and float/integer. These are inlined to allow compiler to optimize away constant numbers

  **Call shape [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12534):**

  ```lm2
  number\fixed\libfixmath\fix16_from_int(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57)

  Source: [fix16.h:54](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L54) · [fix16.h:57](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_cd4c00569622717f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12194)

  Convert string to a fix16_t value Ignores spaces at beginning and end. Returns fix16_overflow if value is too large or there were garbage characters.

  **Call shape [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12194):**

  ```lm2
  number\fixed\libfixmath\fix16_from_str(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-76)

  Source: [fix16.h:240](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L240) · [fix16.h:244](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_98f8c7b426021d21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12414)

  **Call shape [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12414):**

  ```lm2
  number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201)

  Source: [fix16.h:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0b3b143c38652344).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_rad_to_deg](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12224)

  **Call shape [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12224):**

  ```lm2
  number\fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59)

  Source: [fix16.h:59](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c269317eb1c9bd72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12233)

  **Call shape [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12233):**

  ```lm2
  number\fixed\libfixmath\fix16_to_float(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58)

  Source: [fix16.h:58](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1dd2bf772f44f74d).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12242)

  **Call shape [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12242):**

  ```lm2
  number\fixed\libfixmath\fix16_to_int(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61)

  Source: [fix16.h:61](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_52b512171b319b92).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12591)

  Convert fix16_t value to a string. Required buffer length for largest values is 13 bytes.

  **Call shape [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12591):**

  ```lm2
  number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-44)

  Source: [fix16.h:235](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L235) · [fix16.h:238](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1cde697f21d1a5fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

<a id="example-capi_1dd2bf772f44f74d"></a>
### Call template: `number\fixed\fix16_to_float`

Convert the fixed-point encoding 98304 to the exactly representable float 1.5.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        number\fixed\libfixmath\fix16_t: a
        return: float
        run:
            return: number\fixed\fix16_to_float(a)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | `98304` — An admitted fix16_t with raw signed int32_t value 98304, representing 1.5. |

Conditions of this example:

- Use fix16_t from the pinned native header; its value uses signed Q16.16 representation.

The check expects the native result: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

Test execution status: `NOT_RUN`.

<a id="purpose-comparison"></a>
## Comparison and number classification

**Arguments:** `x`, `y`, `lo`, `hi` — Q16.16 values to compare; `lo`/`hi` specify clamp bounds.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12467)

  **Call shape [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12467):**

  ```lm2
  number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116)

  Source: [fix16.h:116](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bfe4e31e1a1a5f32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_clamp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12478)

  **Call shape [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12478):**

  ```lm2
  number\fixed\libfixmath\fix16_max(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114)

  Source: [fix16.h:114](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f1fe33966d5d494f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_max](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12484)

  **Call shape [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12484):**

  ```lm2
  number\fixed\libfixmath\fix16_min(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112)

  Source: [fix16.h:112](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_b5ca9808dbb2600b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_min](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

<a id="purpose-arithmetic"></a>
## Arithmetic

Ordinary and saturating variants handle overflow differently. Choose according to whether the application needs an overflow indication or a result clamped to the representable boundary.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | `fix16_*` operands use Q16.16 and the result keeps that format. |
| `inFract` | `fix16_lerp8/16/32` weights use 8/16/32 fractional bits. In `fract32_*`, this is an unsigned 32-bit fraction. |
| `inVal` | In `fract32_smul/usmul`, an ordinary integer multiplied by the fraction; the result is also an integer. |
| `in` | In `fix_abs`, the signed representation whose unsigned magnitude is returned. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12426)

  Macro for defining fix16_t constant values. The functions above can't be used from e.g. global variable initializers, and their names are quite long also. This macro is useful for constants springled alongside code, e.g. F16(1.234).

  **Call shape [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12426):**

  ```lm2
  number\fixed\libfixmath\fix16_abs(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106)

  Source: [fix16.h:95](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L95) · [fix16.h:106](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f581149da0d44ac4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12255)

  Subtraction and addition with overflow detection. The versions without overflow detection are inlined in the header.

  **Call shape [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12255):**

  ```lm2
  number\fixed\libfixmath\fix16_add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-9)

  **Implementation in header:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-122)

  Source: [fix16.c:5](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L5) · [fix16.h:127](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_be05e5e850bf4240).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_add](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12323)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12323):**

  ```lm2
  number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-379)

  Source: [fix16.c:374](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L374) · [fix16.h:140](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_472d068a83364174).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_div](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)

- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12548)

  **Call shape [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12548):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-510)

  Source: [fix16.h:163](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_55ece7578072760e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp16](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12562)

  **Call shape [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12562):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-518)

  Source: [fix16.h:164](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5dcf640c7bc03370).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp32](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12577)

  Returns the linear interpolation: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Call shape [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12577):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-502)

  Source: [fix16.h:160](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L160) · [fix16.h:162](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6a73e0cff94b57dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp8](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12491)

  Divides the first given fix16_t by the second and returns the result.

  **Call shape [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12491):**

  ```lm2
  number\fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-475)

  Source: [fix16.h:154](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L154) · [fix16.h:156](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_498a72045e026dfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_mod](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12330)

  Multiplies the two given fix16_t's and returns the result.

  **Call shape [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12330):**

  ```lm2
  number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-177)

  Source: [fix16.h:136](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L136) · [fix16.h:138](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_dd1cc40a9a41698c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_mul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12262)

  Saturating arithmetic

  **Call shape [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12262):**

  ```lm2
  number\fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-40)

  Source: [fix16.c:39](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L39) · [fix16.h:130](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_42c3fc7a50803630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sadd](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)

- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12337)

  Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.

  **Call shape [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12337):**

  ```lm2
  number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-459)

  Source: [fix16.c:458](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L458) · [fix16.h:149](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3767905c9b5ab296).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sdiv](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)

- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12344)

  Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.

  **Call shape [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12344):**

  ```lm2
  number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-258)

  Source: [fix16.c:257](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L257) · [fix16.h:145](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_18cdc5209b5d00e9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)

- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12454)

  Returns the square of the given fix16_t.

  **Call shape [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12454):**

  ```lm2
  number\fixed\libfixmath\fix16_sq(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216)

  Source: [fix16.h:214](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L214) · [fix16.h:216](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0516cccff336be1e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sq](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12268)

  **Call shape [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12268):**

  ```lm2
  number\fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-51)

  Source: [fix16.h:132](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c0e4bdc947968493).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_ssub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12274)

  **Call shape [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12274):**

  ```lm2
  number\fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-25)

  **Implementation in header:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-123)

  Source: [fix16.h:128](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_0844185161ffa34f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12405)

  **Call shape [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12405):**

  ```lm2
  number\fixed\libfixmath\fix_abs(input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246)

  Source: [fix16.h:246](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_1a4383b698cc066d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12522)

  Inverts the given fraction, swapping the numerator and the denominator.

  **Call shape [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12522):**

  ```lm2
  number\fixed\libfixmath\fract32_invert(input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-27)

  Source: [fract32.h:24](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L24) · [fract32.h:26](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2ba7596543c72b46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_invert](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12605)

  Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.

  **Call shape [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12605):**

  ```lm2
  number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-36)

  Source: [fract32.h:33](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L33) · [fract32.h:35](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c700a5e255bdb3df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

  **Call shape [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-32)

  Source: [fract32.h:29](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L29) · [fract32.h:31](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_3bb07d635308c741).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_usmul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `inVal` — Unsigned integer for `uint32_log2`; the result is the integer part of its base-2 logarithm.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12643)

  Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

  **Call shape [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12643):**

  ```lm2
  number\fixed\libfixmath\uint32_log2(input_inVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=en#line-5)

  Source: [uint32.h:15](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L15) · [uint32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f94f26a077d4e61b).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: uint32_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `x` — Q16.16 value; floor/ceil return an integer value still encoded as Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12431)

  **Call shape [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12431):**

  ```lm2
  number\fixed\libfixmath\fix16_ceil(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110)

  Source: [fix16.h:110](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5c0074ee8322ff16).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_ceil](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12436)

  **Call shape [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12436):**

  ```lm2
  number\fixed\libfixmath\fix16_floor(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108)

  Source: [fix16.h:108](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_c3a4ffc35ab3cc8a).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_floor](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `inAngle` | Angle in radians, represented as Q16.16. |
| `inValue`, `inX`, `inY` | Inverse-trigonometric input or atan2 coordinates; the result is radians in Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12354)

  Returns the arccosine of the given fix16_t.

  **Call shape [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12354):**

  ```lm2
  number\fixed\libfixmath\fix16_acos(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-156)

  Source: [fix16.h:188](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L188) · [fix16.h:190](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_6054a6a29935a63c).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_acos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12360)

  Returns the arcsine of the given fix16_t.

  **Call shape [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12360):**

  ```lm2
  number\fixed\libfixmath\fix16_asin(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-134)

  Source: [fix16.h:184](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L184) · [fix16.h:186](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_30833f9368e6b123).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_asin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12366)

  Returns the arctangent of the given fix16_t.

  **Call shape [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12366):**

  ```lm2
  number\fixed\libfixmath\fix16_atan(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-230)

  Source: [fix16.h:192](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L192) · [fix16.h:194](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_2eb2d97760baedd6).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_atan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12396)

  Returns the arctangent of inY/inX.

  **Call shape [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12396):**

  ```lm2
  number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-161)

  Source: [fix16.h:196](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L196) · [fix16.h:198](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_faa89674796e4407).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_atan2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12293)

  Returns the cosine of the given fix16_t.

  **Call shape [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12293):**

  ```lm2
  number\fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-118)

  Source: [fix16.h:176](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L176) · [fix16.h:178](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_f2280b5d9af141f7).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_cos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12299)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12299):**

  ```lm2
  number\fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-56)

  Source: [fix16.h:172](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L172) · [fix16.h:174](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_fec4d45ce59e88c5).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12305)

  Returns the sine of the given fix16_t.

  **Call shape [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12305):**

  ```lm2
  number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-23)

  Source: [fix16.h:168](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L168) · [fix16.h:170](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e120abc61c965d4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sin_parabola](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12311)

  Returns the tangent of the given fix16_t.

  **Call shape [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12311):**

  ```lm2
  number\fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-125)

  Source: [fix16.h:180](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L180) · [fix16.h:182](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_8627d20720866ff6).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_tan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

**Arguments:** `inValue`, `x` — Q16.16 input to exp/log/sqrt; result uses the same format.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12372)

  Returns the exponent (e^) of the given fix16_t.

  **Call shape [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12372):**

  ```lm2
  number\fixed\libfixmath\fix16_exp(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-17)

  Source: [fix16.h:219](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L219) · [fix16.h:221](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_e5be00fd202178d4).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_exp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12378)

  Returns the natural logarithm of the given fix16_t.

  **Call shape [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12378):**

  ```lm2
  number\fixed\libfixmath\fix16_log(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-73)

  Source: [fix16.h:223](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L223) · [fix16.h:225](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_bd92956fb2a056d2).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_log](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12442)

  Returns the base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12442):**

  ```lm2
  number\fixed\libfixmath\fix16_log2(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_exp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-177)

  Source: [fix16_exp.c:167](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L167) · [fix16.h:227](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_ea6f20bd7953971d).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)

- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12448)

  Returns the saturated base 2 logarithm of the given fix16_t.

  **Call shape [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12448):**

  ```lm2
  number\fixed\libfixmath\fix16_slog2(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-204)

  Source: [fix16_exp.c:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L201) · [fix16.h:231](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_5ead741d9d33ef88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_slog2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)

- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12384)

  Returns the square root of the given fix16_t.

  **Call shape [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12384):**

  ```lm2
  number\fixed\libfixmath\fix16_sqrt(input_inValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fix16_sqrt.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-12)

  Source: [fix16_sqrt.c:3](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_sqrt.c#L3) · [fix16.h:210](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_160cee2b171c190d).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sqrt](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `inNumerator`, `inDenominator` — Unsigned numerator and denominator; `fract32_create` encodes their ratio as a 32-bit fraction.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12633)

  Creates a fraction using unsigned integers.

  **Result:** a fraction using the given numerator and denominator

  **Call shape [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12633):**

  ```lm2
  number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-5)

  Source: [fract32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L17) · [fract32.h:22](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#method-capi_618bdcb3cef9e74d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_create](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

[All operator groups](../operators.en.md)
