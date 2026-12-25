# Floating-point numbers

Floating-point numbers — the Berkeley SoftFloat and FP16 libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number.float`.

These operations use explicit binary formats: binary16, binary32, binary64, extended 80-bit and binary128. An argument holds the encoding of a number in its format. The `fp16_ieee` conversions use IEEE binary16, while `fp16_alt` uses ARM's alternative 16-bit format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FP16 | [Help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12910) | IEEE and ARM alternative half-precision conversions. |
| Berkeley SoftFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13012) | Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-f80"></a>
### Extended 80-bit format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number.float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14632)

  **Call shape [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14632):**

  ```lm2
  number.float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [extF80M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-62)

  Source: [softfloat.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-292) · [LMX adapter: number.lm2:14622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14622) · [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1002d6d4221d7474).

  <a id="reading-method-capi_1002d6d4221d7474"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14564)

  **Call shape [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14564):**

  ```lm2
  number.float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46) · [extF80M_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-290) · [LMX adapter: number.lm2:14558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14558) · [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0f856cf795768cc3).

  <a id="reading-method-capi_0f856cf795768cc3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14914)

  **Call shape [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14914):**

  ```lm2
  number.float\softfloat\extF80M_to_f16(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46) · [extF80M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-55)

  Source: [softfloat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-287) · [LMX adapter: number.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14909) · [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fddd1b965fde99e8).

  <a id="reading-method-capi_fddd1b965fde99e8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14923)

  **Call shape [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14923):**

  ```lm2
  number.float\softfloat\extF80M_to_f32(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46) · [extF80M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-55)

  Source: [softfloat.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-288) · [LMX adapter: number.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14918) · [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f73e8cd9ef67150f).

  <a id="reading-method-capi_f73e8cd9ef67150f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14932)

  **Call shape [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14932):**

  ```lm2
  number.float\softfloat\extF80M_to_f64(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46) · [extF80M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-55)

  Source: [softfloat.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-289) · [LMX adapter: number.lm2:14927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14927) · [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3a52bcc6461a1d6).

  <a id="reading-method-capi_f3a52bcc6461a1d6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14578)

  **Call shape [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14578):**

  ```lm2
  number.float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [extF80M_to_i32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-58)

  Source: [softfloat.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-281) · [LMX adapter: number.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14569) · [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f2b0b61dd1bb3d5).

  <a id="reading-method-capi_1f2b0b61dd1bb3d5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14469)

  **Call shape [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14469):**

  ```lm2
  number.float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [extF80M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-285) · [LMX adapter: number.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14462) · [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_479160f805fe7565).

  <a id="reading-method-capi_479160f805fe7565"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14591)

  **Call shape [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14591):**

  ```lm2
  number.float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [extF80M_to_i64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-58)

  Source: [softfloat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-282) · [LMX adapter: number.lm2:14582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14582) · [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3494e5a8f4002ac5).

  <a id="reading-method-capi_3494e5a8f4002ac5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14480)

  **Call shape [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14480):**

  ```lm2
  number.float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [extF80M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-286) · [LMX adapter: number.lm2:14473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14473) · [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fbbe1d1c470c333).

  <a id="reading-method-capi_9fbbe1d1c470c333"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14604)

  **Call shape [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14604):**

  ```lm2
  number.float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [extF80M_to_ui32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-58)

  Source: [softfloat.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-279) · [LMX adapter: number.lm2:14595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14595) · [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dc14c34e1eedc9d0).

  <a id="reading-method-capi_dc14c34e1eedc9d0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14491)

  **Call shape [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14491):**

  ```lm2
  number.float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [extF80M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-283) · [LMX adapter: number.lm2:14484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14484) · [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3bdf9cfce9935cb).

  <a id="reading-method-capi_f3bdf9cfce9935cb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14617)

  **Call shape [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14617):**

  ```lm2
  number.float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [extF80M_to_ui64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-58)

  Source: [softfloat.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-280) · [LMX adapter: number.lm2:14608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14608) · [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f610bb96bf8609d0).

  <a id="reading-method-capi_f610bb96bf8609d0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14502)

  **Call shape [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14502):**

  ```lm2
  number.float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [extF80M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-284) · [LMX adapter: number.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14495) · [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_951a27482d72f6be).

  <a id="reading-method-capi_951a27482d72f6be"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13851)

  **Call shape [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13851):**

  ```lm2
  number.float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

  Source: [softfloat.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-264) · [LMX adapter: number.lm2:13842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13842) · [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9b12329295901522).

  <a id="reading-method-capi_9b12329295901522"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13104)

  **Call shape [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13104):**

  ```lm2
  number.float\softfloat\extF80_to_f128(input_arg1)
  ```

  **C implementation:** [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-263) · [LMX adapter: number.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13099) · [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e3c8db0562c27d1).

  <a id="reading-method-capi_7e3c8db0562c27d1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13113)

  **Call shape [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13113):**

  ```lm2
  number.float\softfloat\extF80_to_f16(input_arg1)
  ```

  <a id="worked-capi_ee6225fb6690d562"></a>
  **LMX example · `extF80_to_f16`**

  Collect the inputs of `extF80_to_f16` in one method description.

  ```lm2
  ReadExtF80ToF16:
      inputExtFloat80T1 :number.float\softfloat\extFloat80_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\extF80_to_f16(inputExtFloat80T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-260) · [LMX adapter: number.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13108) · [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee6225fb6690d562).

  <a id="reading-method-capi_ee6225fb6690d562"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13122)

  **Call shape [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13122):**

  ```lm2
  number.float\softfloat\extF80_to_f32(input_arg1)
  ```

  **C implementation:** [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-261) · [LMX adapter: number.lm2:13117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13117) · [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74c51d8a56a4db89).

  <a id="reading-method-capi_74c51d8a56a4db89"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13131)

  **Call shape [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13131):**

  ```lm2
  number.float\softfloat\extF80_to_f64(input_arg1)
  ```

  **C implementation:** [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-262) · [LMX adapter: number.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13126) · [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b34b4a89521e94b1).

  <a id="reading-method-capi_b34b4a89521e94b1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13864)

  **Call shape [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13864):**

  ```lm2
  number.float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

  Source: [softfloat.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-254) · [LMX adapter: number.lm2:13855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13855) · [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e49cbd5044ea73e).

  <a id="reading-method-capi_7e49cbd5044ea73e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13804)

  **Call shape [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13804):**

  ```lm2
  number.float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-258) · [LMX adapter: number.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13797) · [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9f9363ccebc9918d).

  <a id="reading-method-capi_9f9363ccebc9918d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13877)

  **Call shape [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13877):**

  ```lm2
  number.float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

  Source: [softfloat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-255) · [LMX adapter: number.lm2:13868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13868) · [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4af99881e5570623).

  <a id="reading-method-capi_4af99881e5570623"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13815)

  **Call shape [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13815):**

  ```lm2
  number.float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-259) · [LMX adapter: number.lm2:13808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13808) · [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_55a2c4313a72ae71).

  <a id="reading-method-capi_55a2c4313a72ae71"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13890)

  **Call shape [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13890):**

  ```lm2
  number.float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

  Source: [softfloat.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-252) · [LMX adapter: number.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13881) · [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7be9f46360556049).

  <a id="reading-method-capi_7be9f46360556049"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13826)

  **Call shape [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13826):**

  ```lm2
  number.float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-256) · [LMX adapter: number.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13819) · [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9dcfba27417bd69a).

  <a id="reading-method-capi_9dcfba27417bd69a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13903)

  **Call shape [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13903):**

  ```lm2
  number.float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

  Source: [softfloat.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-253) · [LMX adapter: number.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13894) · [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5c42ca9c97b4b34e).

  <a id="reading-method-capi_5c42ca9c97b4b34e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13837)

  **Call shape [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13837):**

  ```lm2
  number.float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-257) · [LMX adapter: number.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13830) · [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_444b15c67f4f881e).

  <a id="reading-method-capi_444b15c67f4f881e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f128"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number.float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14820)

  **Call shape [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14820):**

  ```lm2
  number.float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [f128M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-62)

  Source: [softfloat.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-352) · [LMX adapter: number.lm2:14810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14810) · [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cf3c9892d0592494).

  <a id="reading-method-capi_cf3c9892d0592494"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14741)

  **Call shape [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14741):**

  ```lm2
  number.float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46) · [f128M_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-351) · [LMX adapter: number.lm2:14735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14735) · [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e4dce6287b99599c).

  <a id="reading-method-capi_e4dce6287b99599c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14991)

  **Call shape [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14991):**

  ```lm2
  number.float\softfloat\f128M_to_f16(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46) · [f128M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-55)

  Source: [softfloat.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-348) · [LMX adapter: number.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14986) · [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fe112ec86e2f1854).

  <a id="reading-method-capi_fe112ec86e2f1854"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15000)

  **Call shape [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15000):**

  ```lm2
  number.float\softfloat\f128M_to_f32(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46) · [f128M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-55)

  Source: [softfloat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-349) · [LMX adapter: number.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14995) · [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb14305637199b).

  <a id="reading-method-capi_63eb14305637199b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15009)

  **Call shape [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15009):**

  ```lm2
  number.float\softfloat\f128M_to_f64(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46) · [f128M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-55)

  Source: [softfloat.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-350) · [LMX adapter: number.lm2:15004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15004) · [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_615a7a184f1fcd3c).

  <a id="reading-method-capi_615a7a184f1fcd3c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14766)

  **Call shape [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14766):**

  ```lm2
  number.float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [f128M_to_i32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-57)

  Source: [softfloat.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-342) · [LMX adapter: number.lm2:14757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14757) · [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b40a4221f0c1f748).

  <a id="reading-method-capi_b40a4221f0c1f748"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14644)

  **Call shape [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14644):**

  ```lm2
  number.float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [f128M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-346) · [LMX adapter: number.lm2:14637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14637) · [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56869a0fb2313354).

  <a id="reading-method-capi_56869a0fb2313354"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14779)

  **Call shape [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14779):**

  ```lm2
  number.float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [f128M_to_i64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-57)

  Source: [softfloat.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-343) · [LMX adapter: number.lm2:14770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14770) · [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea172e43efc039f4).

  <a id="reading-method-capi_ea172e43efc039f4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14655)

  **Call shape [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14655):**

  ```lm2
  number.float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [f128M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-347) · [LMX adapter: number.lm2:14648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14648) · [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeadbaa9f5e38b21).

  <a id="reading-method-capi_eeadbaa9f5e38b21"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14792)

  **Call shape [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14792):**

  ```lm2
  number.float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [f128M_to_ui32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-57)

  Source: [softfloat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-340) · [LMX adapter: number.lm2:14783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14783) · [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_114faffd429aa6bd).

  <a id="reading-method-capi_114faffd429aa6bd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14666)

  **Call shape [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14666):**

  ```lm2
  number.float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [f128M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-344) · [LMX adapter: number.lm2:14659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14659) · [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de0a220ec2b84f8).

  <a id="reading-method-capi_0de0a220ec2b84f8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14805)

  **Call shape [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14805):**

  ```lm2
  number.float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [f128M_to_ui64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-57)

  Source: [softfloat.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-341) · [LMX adapter: number.lm2:14796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14796) · [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9db65facb3c89e48).

  <a id="reading-method-capi_9db65facb3c89e48"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14677)

  **Call shape [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14677):**

  ```lm2
  number.float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [f128M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-345) · [LMX adapter: number.lm2:14670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14670) · [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fda389957813416).

  <a id="reading-method-capi_9fda389957813416"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13962)

  **Call shape [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13962):**

  ```lm2
  number.float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

  Source: [softfloat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-324) · [LMX adapter: number.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13953) · [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c4b78dec8c708a76).

  <a id="reading-method-capi_c4b78dec8c708a76"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13244)

  **Call shape [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13244):**

  ```lm2
  number.float\softfloat\f128_to_extF80(input_arg1)
  ```

  **C implementation:** [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-323) · [LMX adapter: number.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13239) · [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75099c018224a30c).

  <a id="reading-method-capi_75099c018224a30c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13253)

  **Call shape [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13253):**

  ```lm2
  number.float\softfloat\f128_to_f16(input_arg1)
  ```

  <a id="worked-capi_1cba2a4a0bb6c817"></a>
  **LMX example · `f128_to_f16`**

  Collect the inputs of `f128_to_f16` in one method description.

  ```lm2
  ReadF128ToF16:
      inputFloat128T1 :number.float\softfloat\float128_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f128_to_f16(inputFloat128T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-320) · [LMX adapter: number.lm2:13248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13248) · [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1cba2a4a0bb6c817).

  <a id="reading-method-capi_1cba2a4a0bb6c817"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13262)

  **Call shape [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13262):**

  ```lm2
  number.float\softfloat\f128_to_f32(input_arg1)
  ```

  **C implementation:** [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-321) · [LMX adapter: number.lm2:13257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13257) · [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_538a348f4e11022f).

  <a id="reading-method-capi_538a348f4e11022f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13271)

  **Call shape [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13271):**

  ```lm2
  number.float\softfloat\f128_to_f64(input_arg1)
  ```

  **C implementation:** [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-322) · [LMX adapter: number.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13266) · [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bca971257a2f4c7).

  <a id="reading-method-capi_1bca971257a2f4c7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13975)

  **Call shape [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13975):**

  ```lm2
  number.float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-314) · [LMX adapter: number.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13966) · [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c26d786613038bba).

  <a id="reading-method-capi_c26d786613038bba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13915)

  **Call shape [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13915):**

  ```lm2
  number.float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-318) · [LMX adapter: number.lm2:13908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13908) · [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_82c6dfae1e837a3b).

  <a id="reading-method-capi_82c6dfae1e837a3b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13988)

  **Call shape [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13988):**

  ```lm2
  number.float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-315) · [LMX adapter: number.lm2:13979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13979) · [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c51bbf6ac76cfb0d).

  <a id="reading-method-capi_c51bbf6ac76cfb0d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13926)

  **Call shape [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13926):**

  ```lm2
  number.float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-319) · [LMX adapter: number.lm2:13919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13919) · [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_03015f5808cacba7).

  <a id="reading-method-capi_03015f5808cacba7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14001)

  **Call shape [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14001):**

  ```lm2
  number.float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

  Source: [softfloat.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-312) · [LMX adapter: number.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13992) · [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_be678feda884549a).

  <a id="reading-method-capi_be678feda884549a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13937)

  **Call shape [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13937):**

  ```lm2
  number.float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-316) · [LMX adapter: number.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13930) · [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ff7fd6ecdfdfdff5).

  <a id="reading-method-capi_ff7fd6ecdfdfdff5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14014)

  **Call shape [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14014):**

  ```lm2
  number.float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

  Source: [softfloat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-313) · [LMX adapter: number.lm2:14005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14005) · [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeeabac9cea86602).

  <a id="reading-method-capi_eeeabac9cea86602"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13948)

  **Call shape [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13948):**

  ```lm2
  number.float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-317) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_166b74eb3ea18aa4).

  <a id="reading-method-capi_166b74eb3ea18aa4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f16"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |
| `h`, `f`, `encoded`, `value` | fp16 input is a 16-bit encoding or float32 value. The `ieee` and `alt` families use their respective 16-bit formats. |

- [`number.float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14095)

  **Call shape [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14095):**

  ```lm2
  number.float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-156) · [LMX adapter: number.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14086) · [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_febe3b1bfaf41f4f).

  <a id="reading-method-capi_febe3b1bfaf41f4f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13384)

  **Call shape [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13384):**

  ```lm2
  number.float\softfloat\f16_to_extF80(input_arg1)
  ```

  **C implementation:** [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-151) · [LMX adapter: number.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13379) · [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dfc4ff11c45061d1).

  <a id="reading-method-capi_dfc4ff11c45061d1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14070)

  **Call shape [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14070):**

  ```lm2
  number.float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46) · [f16_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-154) · [LMX adapter: number.lm2:14064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14064) · [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6f7e94b216025de0).

  <a id="reading-method-capi_6f7e94b216025de0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13393)

  **Call shape [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13393):**

  ```lm2
  number.float\softfloat\f16_to_f128(input_arg1)
  ```

  **C implementation:** [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-152) · [LMX adapter: number.lm2:13388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13388) · [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3aed9e2361e75396).

  <a id="reading-method-capi_3aed9e2361e75396"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14081)

  **Call shape [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14081):**

  ```lm2
  number.float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46) · [f16_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-155) · [LMX adapter: number.lm2:14075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14075) · [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_addf765250d37a86).

  <a id="reading-method-capi_addf765250d37a86"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13402)

  **Call shape [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13402):**

  ```lm2
  number.float\softfloat\f16_to_f32(input_arg1)
  ```

  **C implementation:** [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-148) · [LMX adapter: number.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13397) · [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_37a8588cd062157d).

  <a id="reading-method-capi_37a8588cd062157d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13411)

  **Call shape [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13411):**

  ```lm2
  number.float\softfloat\f16_to_f64(input_arg1)
  ```

  **C implementation:** [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-149) · [LMX adapter: number.lm2:13406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13406) · [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5cf6d280930e7ffd).

  <a id="reading-method-capi_5cf6d280930e7ffd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14108)

  **Call shape [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14108):**

  ```lm2
  number.float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-142) · [LMX adapter: number.lm2:14099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14099) · [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e47e41f55af57379).

  <a id="reading-method-capi_e47e41f55af57379"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14026)

  **Call shape [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14026):**

  ```lm2
  number.float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-146) · [LMX adapter: number.lm2:14019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14019) · [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aafbfef62f72b831).

  <a id="reading-method-capi_aafbfef62f72b831"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14121)

  **Call shape [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14121):**

  ```lm2
  number.float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-143) · [LMX adapter: number.lm2:14112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14112) · [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_652e1bb744d6692f).

  <a id="reading-method-capi_652e1bb744d6692f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14037)

  **Call shape [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14037):**

  ```lm2
  number.float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-147) · [LMX adapter: number.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14030) · [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eec5038a3ae861d2).

  <a id="reading-method-capi_eec5038a3ae861d2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14134)

  **Call shape [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14134):**

  ```lm2
  number.float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-140) · [LMX adapter: number.lm2:14125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14125) · [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a798365d89d4c60).

  <a id="reading-method-capi_1a798365d89d4c60"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14048)

  **Call shape [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14048):**

  ```lm2
  number.float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-144) · [LMX adapter: number.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14041) · [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_18fc02fb3415981c).

  <a id="reading-method-capi_18fc02fb3415981c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14147)

  **Call shape [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14147):**

  ```lm2
  number.float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-141) · [LMX adapter: number.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14138) · [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_056677fc1f126126).

  <a id="reading-method-capi_056677fc1f126126"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14059)

  **Call shape [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14059):**

  ```lm2
  number.float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-145) · [LMX adapter: number.lm2:14052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14052) · [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a84325ff4a13c28).

  <a id="reading-method-capi_7a84325ff4a13c28"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12921)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

  **Call shape [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12921):**

  ```lm2
  number.float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914)

  Source: [fp16.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-487) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914) · [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_787b339a01eaeb12).

  <a id="reading-method-capi_787b339a01eaeb12"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12987)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12987):**

  ```lm2
  number.float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation doesn't use any floating-point operations.

  </details>

  **Implementation in header:** [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980)

  Source: [fp16.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-313) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980) · [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e9c66d559c0d3541).

  <a id="reading-method-capi_e9c66d559c0d3541"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12969)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12969):**

  ```lm2
  number.float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962)

  Source: [fp16.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-385) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962) · [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_d4fe9dfd00889900).

  <a id="reading-method-capi_d4fe9dfd00889900"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12928)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

  **Call shape [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12928):**

  ```lm2
  number.float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914)

  Source: [fp16.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-249) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914) · [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12914)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e913ebfed223b8ee).

  <a id="reading-method-capi_e913ebfed223b8ee"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

  <a id="scenario-more_science_half_precision_storage"></a>
  **Storing a sample in half precision**

  Pack the sample 1.5 into the 16-bit IEEE 754 binary16 format and restore it to float. This value is exactly representable in both formats.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  HalfPrecisionStorage:
      return: int
      run:
          stored :uint16_t number.float\fp16_ieee_from_fp32_value(1.5)
          restored :float number.float\fp16_ieee_to_fp32_value(stored)
          standard.assert(stored = 0x3E00)
          standard.assert(restored = 1.5)
          standard.puts("binary16 = 0x3E00; restored = 1.5")
          return: 0
  ```

  Its binary16 code is 0x3E00 and the restored sample is 1.5. The checks cover both the stored representation and exact recovery for this input.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=en&ref=main#line-1)

- [`number.float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12994)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12994):**

  ```lm2
  number.float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation doesn't use any floating-point operations.

  </details>

  **Implementation in header:** [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980)

  Source: [fp16.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-27) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980) · [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12980)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_28c5f578890d1dbf).

  <a id="reading-method-capi_28c5f578890d1dbf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12976)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12976):**

  ```lm2
  number.float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  <a id="worked-capi_489e42148ed8b5b6"></a>
  **LMX example · `fp16_ieee_to_fp32_value`**

  Read a 16-bit IEEE 754 pixel value as a float.

  ```lm2
  bits :uint16_t 0x3800
  intensity :float number.float\fp16\fp16_ieee_to_fp32_value(bits)
  ```

  The pattern 0x3800 represents 0.5, half of full intensity.

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962)

  Source: [fp16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-108) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962) · [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12962)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_489e42148ed8b5b6).

  <a id="reading-method-capi_489e42148ed8b5b6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12937)

  **Call shape [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12937):**

  ```lm2
  number.float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  **C implementation:** [lmx_fp16.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-6)

  Source: [lmx_fp16.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-8) · [LMX adapter: number.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12932)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_116ba00baa7b24a7).

  <a id="reading-method-capi_116ba00baa7b24a7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12952)

  **Call shape [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12952):**

  ```lm2
  number.float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  **C implementation:** [lmx_fp16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-5)

  Source: [lmx_fp16.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-7) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12947)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_21e753e6992e30af).

  <a id="reading-method-capi_21e753e6992e30af"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12942)

  **Call shape [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12942):**

  ```lm2
  number.float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  **C implementation:** [lmx_fp16.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-4)

  Source: [lmx_fp16.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-6) · [LMX adapter: number.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12932)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_13a34a69631f0371).

  <a id="reading-method-capi_13a34a69631f0371"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12958)

  Explicit scalar C entries for header-only FP16; no native half ABI needed.

  **Call shape [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12958):**

  ```lm2
  number.float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  **C implementation:** [lmx_fp16.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-3)

  Source: [lmx_fp16.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-4) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12947) · [lmx_fp16.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-5) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12947)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e39a35e284e54833).

  <a id="reading-method-capi_e39a35e284e54833"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="example-capi_e39a35e284e54833"></a>
#### LMX example · `lmx_fp16_ieee_to_float`

The file holds an IEEE binary16 value. Decode bit pattern `0x3E00` as a float.

```lm2
DecodeHalf:
    return: float
    run:
        bits :uint16_t 0x3E00
        return: number.float\fp16\lmx_fp16_ieee_to_float(bits)
```

The value is 1.5. Converting the pattern as an ordinary integer would produce a different number.

[`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e39a35e284e54833) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L60)

**Practical examples**

- [Storing a sample in half precision](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#scenario-more_science_half_precision_storage)

<a id="family-f32"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number.float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14228)

  **Call shape [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14228):**

  ```lm2
  number.float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-191) · [LMX adapter: number.lm2:14219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14219) · [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4994121b4e3246b2).

  <a id="reading-method-capi_4994121b4e3246b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13524)

  **Call shape [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13524):**

  ```lm2
  number.float\softfloat\f32_to_extF80(input_arg1)
  ```

  **C implementation:** [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-186) · [LMX adapter: number.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13519) · [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_849c49e7bb0fc719).

  <a id="reading-method-capi_849c49e7bb0fc719"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14203)

  **Call shape [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14203):**

  ```lm2
  number.float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46) · [f32_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-189) · [LMX adapter: number.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14197) · [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_66e23123cc04b97a).

  <a id="reading-method-capi_66e23123cc04b97a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13533)

  **Call shape [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13533):**

  ```lm2
  number.float\softfloat\f32_to_f128(input_arg1)
  ```

  **C implementation:** [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-187) · [LMX adapter: number.lm2:13528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13528) · [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3e1627ba868a04fc).

  <a id="reading-method-capi_3e1627ba868a04fc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14214)

  **Call shape [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14214):**

  ```lm2
  number.float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46) · [f32_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-190) · [LMX adapter: number.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14208) · [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_89df8c77abc0ff83).

  <a id="reading-method-capi_89df8c77abc0ff83"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13542)

  **Call shape [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13542):**

  ```lm2
  number.float\softfloat\f32_to_f16(input_arg1)
  ```

  <a id="worked-capi_28aad585384401b0"></a>
  **LMX example · `f32_to_f16`**

  Collect the inputs of `f32_to_f16` in one method description.

  ```lm2
  ReadF32ToF16:
      inputFloat32T1 :number.float\softfloat\float32_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f32_to_f16(inputFloat32T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-183) · [LMX adapter: number.lm2:13537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13537) · [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28aad585384401b0).

  <a id="reading-method-capi_28aad585384401b0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13551)

  **Call shape [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13551):**

  ```lm2
  number.float\softfloat\f32_to_f64(input_arg1)
  ```

  **C implementation:** [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-184) · [LMX adapter: number.lm2:13546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13546) · [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7db3420859b1d046).

  <a id="reading-method-capi_7db3420859b1d046"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14241)

  **Call shape [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14241):**

  ```lm2
  number.float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-177) · [LMX adapter: number.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14232) · [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0b828faba2b87286).

  <a id="reading-method-capi_0b828faba2b87286"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159)

  **Call shape [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159):**

  ```lm2
  number.float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-181) · [LMX adapter: number.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14152) · [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb69b936060ee4).

  <a id="reading-method-capi_63eb69b936060ee4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14254)

  **Call shape [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14254):**

  ```lm2
  number.float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-178) · [LMX adapter: number.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14245) · [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ddb89d6aa8b44a28).

  <a id="reading-method-capi_ddb89d6aa8b44a28"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14170)

  **Call shape [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14170):**

  ```lm2
  number.float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-182) · [LMX adapter: number.lm2:14163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14163) · [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3f52f440eb3a21f2).

  <a id="reading-method-capi_3f52f440eb3a21f2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14267)

  **Call shape [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14267):**

  ```lm2
  number.float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-175) · [LMX adapter: number.lm2:14258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14258) · [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2028477b5d6154df).

  <a id="reading-method-capi_2028477b5d6154df"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14181)

  **Call shape [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14181):**

  ```lm2
  number.float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-179) · [LMX adapter: number.lm2:14174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14174) · [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_98a289244468c645).

  <a id="reading-method-capi_98a289244468c645"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14280)

  **Call shape [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14280):**

  ```lm2
  number.float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-176) · [LMX adapter: number.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14271) · [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d8aa5f118dccb1ad).

  <a id="reading-method-capi_d8aa5f118dccb1ad"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14192)

  **Call shape [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14192):**

  ```lm2
  number.float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-180) · [LMX adapter: number.lm2:14185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14185) · [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_236609e67e664ff8).

  <a id="reading-method-capi_236609e67e664ff8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f64"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number.float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14361)

  **Call shape [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14361):**

  ```lm2
  number.float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-226) · [LMX adapter: number.lm2:14352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14352) · [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4819eb8bf0337227).

  <a id="reading-method-capi_4819eb8bf0337227"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13664)

  **Call shape [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13664):**

  ```lm2
  number.float\softfloat\f64_to_extF80(input_arg1)
  ```

  **C implementation:** [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-221) · [LMX adapter: number.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13659) · [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38eafd6b6a8d08af).

  <a id="reading-method-capi_38eafd6b6a8d08af"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14336)

  **Call shape [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14336):**

  ```lm2
  number.float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46) · [f64_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-224) · [LMX adapter: number.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14330) · [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aca2746ce08ddcac).

  <a id="reading-method-capi_aca2746ce08ddcac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13673)

  **Call shape [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13673):**

  ```lm2
  number.float\softfloat\f64_to_f128(input_arg1)
  ```

  **C implementation:** [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-222) · [LMX adapter: number.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13668) · [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea491535809c2176).

  <a id="reading-method-capi_ea491535809c2176"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14347)

  **Call shape [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14347):**

  ```lm2
  number.float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46) · [f64_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-225) · [LMX adapter: number.lm2:14341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14341) · [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3350cba54d40e24a).

  <a id="reading-method-capi_3350cba54d40e24a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13682)

  **Call shape [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13682):**

  ```lm2
  number.float\softfloat\f64_to_f16(input_arg1)
  ```

  <a id="worked-capi_daba76c8b437021a"></a>
  **LMX example · `f64_to_f16`**

  Collect the inputs of `f64_to_f16` in one method description.

  ```lm2
  ReadF64ToF16:
      inputFloat64T1 :number.float\softfloat\float64_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f64_to_f16(inputFloat64T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-218) · [LMX adapter: number.lm2:13677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13677) · [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_daba76c8b437021a).

  <a id="reading-method-capi_daba76c8b437021a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13691)

  **Call shape [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13691):**

  ```lm2
  number.float\softfloat\f64_to_f32(input_arg1)
  ```

  **C implementation:** [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-219) · [LMX adapter: number.lm2:13686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13686) · [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2469eaac1af29340).

  <a id="reading-method-capi_2469eaac1af29340"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14374)

  **Call shape [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14374):**

  ```lm2
  number.float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-212) · [LMX adapter: number.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14365) · [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b39fc24050b99e8f).

  <a id="reading-method-capi_b39fc24050b99e8f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14292)

  **Call shape [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14292):**

  ```lm2
  number.float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-216) · [LMX adapter: number.lm2:14285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14285) · [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4c7ece6c702a4992).

  <a id="reading-method-capi_4c7ece6c702a4992"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14387)

  **Call shape [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14387):**

  ```lm2
  number.float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-213) · [LMX adapter: number.lm2:14378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14378) · [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_54311251a136ed87).

  <a id="reading-method-capi_54311251a136ed87"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14303)

  **Call shape [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14303):**

  ```lm2
  number.float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-217) · [LMX adapter: number.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14296) · [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0970eaa65dfa1645).

  <a id="reading-method-capi_0970eaa65dfa1645"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14400)

  **Call shape [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14400):**

  ```lm2
  number.float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-210) · [LMX adapter: number.lm2:14391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14391) · [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_47df121659794e20).

  <a id="reading-method-capi_47df121659794e20"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14314)

  **Call shape [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14314):**

  ```lm2
  number.float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-214) · [LMX adapter: number.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14307) · [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bb35110b97238306).

  <a id="reading-method-capi_bb35110b97238306"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14413)

  **Call shape [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14413):**

  ```lm2
  number.float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-211) · [LMX adapter: number.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14404) · [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3dff10b9188e7a36).

  <a id="reading-method-capi_3dff10b9188e7a36"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14325)

  **Call shape [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14325):**

  ```lm2
  number.float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-215) · [LMX adapter: number.lm2:14318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14318) · [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a3ff5f38ab3dadf).

  <a id="reading-method-capi_7a3ff5f38ab3dadf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input integer of the indicated signedness and width. |
| `arg2` | In `to_extF80M`/`to_f128M`, output representation storage; other forms return the number by value. |

- [`number.float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13710)

  **Call shape [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13710):**

  ```lm2
  number.float\softfloat\i32_to_extF80(input_arg1)
  ```

  **C implementation:** [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

  Source: [softfloat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-122) · [LMX adapter: number.lm2:13705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13705) · [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_10b19992bd17699f).

  <a id="reading-method-capi_10b19992bd17699f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14424)

  **Call shape [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14424):**

  ```lm2
  number.float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44) · [i32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-125) · [LMX adapter: number.lm2:14418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14418) · [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fcb4719d2ce6005d).

  <a id="reading-method-capi_fcb4719d2ce6005d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13719)

  **Call shape [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13719):**

  ```lm2
  number.float\softfloat\i32_to_f128(input_arg1)
  ```

  **C implementation:** [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-123) · [LMX adapter: number.lm2:13714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13714) · [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5af0a93eec380674).

  <a id="reading-method-capi_5af0a93eec380674"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14435)

  **Call shape [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14435):**

  ```lm2
  number.float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44) · [i32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-126) · [LMX adapter: number.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14429) · [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_df25cf787b40def7).

  <a id="reading-method-capi_df25cf787b40def7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13728)

  **Call shape [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13728):**

  ```lm2
  number.float\softfloat\i32_to_f16(input_arg1)
  ```

  <a id="worked-capi_22bda176c9691dbc"></a>
  **LMX example · `i32_to_f16`**

  Collect the inputs of `i32_to_f16` in one method description.

  ```lm2
  ReadI32ToF16:
      inputInt32T1 :int32_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\i32_to_f16(inputInt32T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

  Source: [softfloat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-118) · [LMX adapter: number.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13723) · [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_22bda176c9691dbc).

  <a id="reading-method-capi_22bda176c9691dbc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13737)

  **Call shape [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13737):**

  ```lm2
  number.float\softfloat\i32_to_f32(input_arg1)
  ```

  **C implementation:** [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

  Source: [softfloat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-119) · [LMX adapter: number.lm2:13732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13732) · [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ed3a4857704fb89).

  <a id="reading-method-capi_5ed3a4857704fb89"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13746)

  **Call shape [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13746):**

  ```lm2
  number.float\softfloat\i32_to_f64(input_arg1)
  ```

  **C implementation:** [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

  Source: [softfloat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-120) · [LMX adapter: number.lm2:13741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13741) · [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a08f820bca338b0).

  <a id="reading-method-capi_1a08f820bca338b0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13756)

  **Call shape [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13756):**

  ```lm2
  number.float\softfloat\i64_to_extF80(input_arg1)
  ```

  **C implementation:** [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

  Source: [softfloat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-131) · [LMX adapter: number.lm2:13751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13751) · [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f78e2183c87fc9ea).

  <a id="reading-method-capi_f78e2183c87fc9ea"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14446)

  **Call shape [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14446):**

  ```lm2
  number.float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44) · [i64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-134) · [LMX adapter: number.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14440) · [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5863428645b2266f).

  <a id="reading-method-capi_5863428645b2266f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13765)

  **Call shape [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13765):**

  ```lm2
  number.float\softfloat\i64_to_f128(input_arg1)
  ```

  **C implementation:** [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-132) · [LMX adapter: number.lm2:13760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13760) · [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7c4d4013721787be).

  <a id="reading-method-capi_7c4d4013721787be"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14457)

  **Call shape [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14457):**

  ```lm2
  number.float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44) · [i64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-135) · [LMX adapter: number.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14451) · [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_42151f4d9d1e3575).

  <a id="reading-method-capi_42151f4d9d1e3575"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13774)

  **Call shape [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13774):**

  ```lm2
  number.float\softfloat\i64_to_f16(input_arg1)
  ```

  **C implementation:** [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

  Source: [softfloat.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-127) · [LMX adapter: number.lm2:13769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13769) · [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_032dcfbe10dfe46c).

  <a id="reading-method-capi_032dcfbe10dfe46c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13783)

  **Call shape [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13783):**

  ```lm2
  number.float\softfloat\i64_to_f32(input_arg1)
  ```

  **C implementation:** [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

  Source: [softfloat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-128) · [LMX adapter: number.lm2:13778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13778) · [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_081060c4cf847de7).

  <a id="reading-method-capi_081060c4cf847de7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13792)

  **Call shape [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13792):**

  ```lm2
  number.float\softfloat\i64_to_f64(input_arg1)
  ```

  **C implementation:** [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

  Source: [softfloat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-129) · [LMX adapter: number.lm2:13787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13787) · [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a54e23e7563eaa6).

  <a id="reading-method-capi_1a54e23e7563eaa6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15028)

  **Call shape [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15028):**

  ```lm2
  number.float\softfloat\ui32_to_extF80(input_arg1)
  ```

  **C implementation:** [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

  Source: [softfloat.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-104) · [LMX adapter: number.lm2:15023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15023) · [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_722ab3432edc31dc).

  <a id="reading-method-capi_722ab3432edc31dc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14831)

  **Call shape [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14831):**

  ```lm2
  number.float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44) · [ui32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-107) · [LMX adapter: number.lm2:14825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14825) · [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_282ff5ae017532f1).

  <a id="reading-method-capi_282ff5ae017532f1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15037)

  **Call shape [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15037):**

  ```lm2
  number.float\softfloat\ui32_to_f128(input_arg1)
  ```

  **C implementation:** [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-105) · [LMX adapter: number.lm2:15032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15032) · [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b2a4324e0d66d0a3).

  <a id="reading-method-capi_b2a4324e0d66d0a3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14842)

  **Call shape [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14842):**

  ```lm2
  number.float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44) · [ui32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-108) · [LMX adapter: number.lm2:14836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14836) · [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee11b7af19d433fd).

  <a id="reading-method-capi_ee11b7af19d433fd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15046)

  **Call shape [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15046):**

  ```lm2
  number.float\softfloat\ui32_to_f16(input_arg1)
  ```

  **C implementation:** [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

  Source: [softfloat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-100) · [LMX adapter: number.lm2:15041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15041) · [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8bfbdb6e8f845964).

  <a id="reading-method-capi_8bfbdb6e8f845964"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15055)

  **Call shape [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15055):**

  ```lm2
  number.float\softfloat\ui32_to_f32(input_arg1)
  ```

  **C implementation:** [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

  Source: [softfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-101) · [LMX adapter: number.lm2:15050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15050) · [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_99742a7a9cfc8820).

  <a id="reading-method-capi_99742a7a9cfc8820"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15064)

  **Call shape [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15064):**

  ```lm2
  number.float\softfloat\ui32_to_f64(input_arg1)
  ```

  **C implementation:** [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

  Source: [softfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-102) · [LMX adapter: number.lm2:15059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15059) · [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_52f05f046b9e3296).

  <a id="reading-method-capi_52f05f046b9e3296"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15074)

  **Call shape [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15074):**

  ```lm2
  number.float\softfloat\ui64_to_extF80(input_arg1)
  ```

  **C implementation:** [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

  Source: [softfloat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-113) · [LMX adapter: number.lm2:15069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15069) · [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e8bdc436e2c60340).

  <a id="reading-method-capi_e8bdc436e2c60340"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14853)

  **Call shape [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14853):**

  ```lm2
  number.float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44) · [ui64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-116) · [LMX adapter: number.lm2:14847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14847) · [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2f3df2b04b59a405).

  <a id="reading-method-capi_2f3df2b04b59a405"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15083)

  **Call shape [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15083):**

  ```lm2
  number.float\softfloat\ui64_to_f128(input_arg1)
  ```

  **C implementation:** [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-114) · [LMX adapter: number.lm2:15078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15078) · [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e31075d1ac295b39).

  <a id="reading-method-capi_e31075d1ac295b39"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14864)

  **Call shape [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14864):**

  ```lm2
  number.float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44) · [ui64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-117) · [LMX adapter: number.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14858) · [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b5e816686d88197b).

  <a id="reading-method-capi_b5e816686d88197b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15092)

  **Call shape [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15092):**

  ```lm2
  number.float\softfloat\ui64_to_f16(input_arg1)
  ```

  **C implementation:** [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

  Source: [softfloat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-109) · [LMX adapter: number.lm2:15087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15087) · [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2eae39082113d72b).

  <a id="reading-method-capi_2eae39082113d72b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15101)

  **Call shape [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15101):**

  ```lm2
  number.float\softfloat\ui64_to_f32(input_arg1)
  ```

  **C implementation:** [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

  Source: [softfloat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-110) · [LMX adapter: number.lm2:15096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15096) · [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_06912acde5b8bfcf).

  <a id="reading-method-capi_06912acde5b8bfcf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15110)

  **Call shape [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15110):**

  ```lm2
  number.float\softfloat\ui64_to_f64(input_arg1)
  ```

  **C implementation:** [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

  Source: [softfloat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-111) · [LMX adapter: number.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15105) · [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3257adc27c9c1541).

  <a id="reading-method-capi_3257adc27c9c1541"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-f80-2"></a>
### Extended 80-bit format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number.float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14875)

  **Call shape [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14875):**

  ```lm2
  number.float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46) · [extF80M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-55)

  Source: [softfloat.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-300) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9c10f0333a91d9a1).

  <a id="reading-method-capi_9c10f0333a91d9a1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14881)

  **Call shape [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14881):**

  ```lm2
  number.float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45) · [extF80M_eq_signaling.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-54)

  Source: [softfloat.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-303) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e22a675c48404dea).

  <a id="reading-method-capi_e22a675c48404dea"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14941)

  **Call shape [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14941):**

  ```lm2
  number.float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  **C implementation:** [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

  Source: [softfloat.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-306) · [LMX adapter: number.lm2:14936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14936) · [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f0887eb8142be3).

  <a id="reading-method-capi_53f0887eb8142be3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14887)

  **Call shape [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14887):**

  ```lm2
  number.float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45) · [extF80M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-54)

  Source: [softfloat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-301) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4cb8d3c3b0a5f3cd).

  <a id="reading-method-capi_4cb8d3c3b0a5f3cd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14893)

  **Call shape [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14893):**

  ```lm2
  number.float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46) · [extF80M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-55)

  Source: [softfloat.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-304) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ca16ee433bf305b2).

  <a id="reading-method-capi_ca16ee433bf305b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14899)

  **Call shape [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14899):**

  ```lm2
  number.float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45) · [extF80M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-54)

  Source: [softfloat.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-302) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a69c627293310b0b).

  <a id="reading-method-capi_a69c627293310b0b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14905)

  **Call shape [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14905):**

  ```lm2
  number.float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46) · [extF80M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-55)

  Source: [softfloat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-305) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e24a37a703d0176).

  <a id="reading-method-capi_1e24a37a703d0176"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13065)

  **Call shape [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13065):**

  ```lm2
  number.float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

  Source: [softfloat.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-271) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4927f978f652b68d).

  <a id="reading-method-capi_4927f978f652b68d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13071)

  **Call shape [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13071):**

  ```lm2
  number.float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-274) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f2c93a4c8c3dc3b9).

  <a id="reading-method-capi_f2c93a4c8c3dc3b9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13140)

  **Call shape [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13140):**

  ```lm2
  number.float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_e7f3d13c0dab62a7"></a>
  **LMX example · `extF80_isSignalingNaN`**

  Record the answer from `extF80_isSignalingNaN` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-277) · [LMX adapter: number.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13135) · [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e7f3d13c0dab62a7).

  <a id="reading-method-capi_e7f3d13c0dab62a7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13077)

  **Call shape [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13077):**

  ```lm2
  number.float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

  Source: [softfloat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-272) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2fb942029a90981d).

  <a id="reading-method-capi_2fb942029a90981d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13083)

  **Call shape [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13083):**

  ```lm2
  number.float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-275) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bf2f94eeb71d1c3).

  <a id="reading-method-capi_1bf2f94eeb71d1c3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13089)

  **Call shape [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13089):**

  ```lm2
  number.float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

  Source: [softfloat.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-273) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d67e2002221dfbe5).

  <a id="reading-method-capi_d67e2002221dfbe5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13095)

  **Call shape [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13095):**

  ```lm2
  number.float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-276) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13059) · [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_938ef553ab52c13d).

  <a id="reading-method-capi_938ef553ab52c13d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f128-2"></a>
### binary128 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number.float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14952)

  **Call shape [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14952):**

  ```lm2
  number.float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46) · [f128M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-55)

  Source: [softfloat.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-363) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_367e49654803618c).

  <a id="reading-method-capi_367e49654803618c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14958)

  **Call shape [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14958):**

  ```lm2
  number.float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46) · [f128M_eq_signaling.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-55)

  Source: [softfloat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-366) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9ffe5a187fec92f8).

  <a id="reading-method-capi_9ffe5a187fec92f8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15018)

  **Call shape [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15018):**

  ```lm2
  number.float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  **C implementation:** [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

  Source: [softfloat.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-369) · [LMX adapter: number.lm2:15013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15013) · [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5e30659d2e11738f).

  <a id="reading-method-capi_5e30659d2e11738f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14964)

  **Call shape [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14964):**

  ```lm2
  number.float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45) · [f128M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-54)

  Source: [softfloat.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-364) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_16e05efc015b3bbf).

  <a id="reading-method-capi_16e05efc015b3bbf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14970)

  **Call shape [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14970):**

  ```lm2
  number.float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46) · [f128M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-55)

  Source: [softfloat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-367) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_78b28f0b8494876f).

  <a id="reading-method-capi_78b28f0b8494876f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14976)

  **Call shape [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14976):**

  ```lm2
  number.float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45) · [f128M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-54)

  Source: [softfloat.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-365) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75a53630764a7267).

  <a id="reading-method-capi_75a53630764a7267"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14982)

  **Call shape [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14982):**

  ```lm2
  number.float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46) · [f128M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-55)

  Source: [softfloat.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-368) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1165404494c28f93).

  <a id="reading-method-capi_1165404494c28f93"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13205)

  **Call shape [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13205):**

  ```lm2
  number.float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

  Source: [softfloat.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-332) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_21bab0c7a628db79).

  <a id="reading-method-capi_21bab0c7a628db79"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13211)

  **Call shape [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13211):**

  ```lm2
  number.float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-335) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a4eae39389ab0bdc).

  <a id="reading-method-capi_a4eae39389ab0bdc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13280)

  **Call shape [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13280):**

  ```lm2
  number.float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_28cd63699e3b2710"></a>
  **LMX example · `f128_isSignalingNaN`**

  Record the answer from `f128_isSignalingNaN` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f128_isSignalingNaN(inputFloat128T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-338) · [LMX adapter: number.lm2:13275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13275) · [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28cd63699e3b2710).

  <a id="reading-method-capi_28cd63699e3b2710"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L13217)

  **Call shape [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L13217):**

  ```lm2
  number.float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

  Source: [softfloat.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-333) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e03647c6046b8b6b).

  <a id="reading-method-capi_e03647c6046b8b6b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13223)

  **Call shape [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13223):**

  ```lm2
  number.float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-336) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c034cf49c61de0ba).

  <a id="reading-method-capi_c034cf49c61de0ba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13229)

  **Call shape [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13229):**

  ```lm2
  number.float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

  Source: [softfloat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-334) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4a88891c2ff3da4).

  <a id="reading-method-capi_f4a88891c2ff3da4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13235)

  **Call shape [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13235):**

  ```lm2
  number.float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-337) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13199) · [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f57d8d5e6c976a2).

  <a id="reading-method-capi_1f57d8d5e6c976a2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f16-2"></a>
### 16-bit representations

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number.float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13345)

  **Call shape [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13345):**

  ```lm2
  number.float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

  Source: [softfloat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-164) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e5ece3dd9a6085b).

  <a id="reading-method-capi_1e5ece3dd9a6085b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13351)

  **Call shape [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13351):**

  ```lm2
  number.float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-167) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2cedf6ac2fef4200).

  <a id="reading-method-capi_2cedf6ac2fef4200"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13420)

  **Call shape [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13420):**

  ```lm2
  number.float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_eeb4e8e65c25d83e"></a>
  **LMX example · `f16_isSignalingNaN`**

  Record the answer from `f16_isSignalingNaN` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f16_isSignalingNaN(inputFloat16T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-170) · [LMX adapter: number.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13415) · [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeb4e8e65c25d83e).

  <a id="reading-method-capi_eeb4e8e65c25d83e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L13357)

  **Call shape [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L13357):**

  ```lm2
  number.float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

  Source: [softfloat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-165) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f4e66b4d14c5ec).

  <a id="reading-method-capi_53f4e66b4d14c5ec"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13363)

  **Call shape [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13363):**

  ```lm2
  number.float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-168) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c38367ae37aafbb7).

  <a id="reading-method-capi_c38367ae37aafbb7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13369)

  **Call shape [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13369):**

  ```lm2
  number.float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

  Source: [softfloat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-166) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b33be2445b6e9bdc).

  <a id="reading-method-capi_b33be2445b6e9bdc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13375)

  **Call shape [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13375):**

  ```lm2
  number.float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-169) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13339) · [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9a47e8520825d2af).

  <a id="reading-method-capi_9a47e8520825d2af"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f32-2"></a>
### binary32 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number.float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13485)

  **Call shape [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13485):**

  ```lm2
  number.float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

  Source: [softfloat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-199) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fd52152f1afd7d6e).

  <a id="reading-method-capi_fd52152f1afd7d6e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13491)

  **Call shape [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13491):**

  ```lm2
  number.float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-202) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de97c8e36c23621).

  <a id="reading-method-capi_0de97c8e36c23621"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13560)

  **Call shape [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13560):**

  ```lm2
  number.float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_85f75ff6579b686d"></a>
  **LMX example · `f32_isSignalingNaN`**

  Record the answer from `f32_isSignalingNaN` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f32_isSignalingNaN(inputFloat32T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-205) · [LMX adapter: number.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13555) · [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_85f75ff6579b686d).

  <a id="reading-method-capi_85f75ff6579b686d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L13497)

  **Call shape [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L13497):**

  ```lm2
  number.float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

  Source: [softfloat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-200) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7f0c90ad9c95c5e7).

  <a id="reading-method-capi_7f0c90ad9c95c5e7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13503)

  **Call shape [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13503):**

  ```lm2
  number.float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-203) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b381e09c412785d5).

  <a id="reading-method-capi_b381e09c412785d5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13509)

  **Call shape [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13509):**

  ```lm2
  number.float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

  Source: [softfloat.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-201) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_514e1c00bc14146b).

  <a id="reading-method-capi_514e1c00bc14146b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13515)

  **Call shape [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13515):**

  ```lm2
  number.float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-204) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13479) · [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_afcb79a64d31dccf).

  <a id="reading-method-capi_afcb79a64d31dccf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### LMX example · `f32_eq`

Two `float32_t` values hold zero as `0x00000000` and `0x80000000`. Compare their numeric values under IEEE 754.

```lm2
SignedZeros:
    positive :number.float\softfloat\float32_t
    negative :number.float\softfloat\float32_t
    return: native_bool
    run:
        return: number.float\softfloat\f32_eq(positive negative)
```

The result is true. Their sign bits differ but both values are zero.

[`f32_eq`](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fd52152f1afd7d6e) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L50) · [Call check](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L63)

**Practical examples**

- [Exact addition and IEEE 754 rounding flags](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#scenario-more_science_ieee_addition_flags)

<a id="family-f64-2"></a>
### binary64 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number.float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13625)

  **Call shape [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13625):**

  ```lm2
  number.float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

  Source: [softfloat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-234) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_313bcb4f4ad97903).

  <a id="reading-method-capi_313bcb4f4ad97903"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13631)

  **Call shape [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13631):**

  ```lm2
  number.float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-237) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74b0c44f609a993c).

  <a id="reading-method-capi_74b0c44f609a993c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13700)

  **Call shape [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13700):**

  ```lm2
  number.float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_4e35b65da2f7a2ec"></a>
  **LMX example · `f64_isSignalingNaN`**

  Record the answer from `f64_isSignalingNaN` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f64_isSignalingNaN(inputFloat64T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-240) · [LMX adapter: number.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13695) · [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4e35b65da2f7a2ec).

  <a id="reading-method-capi_4e35b65da2f7a2ec"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L13637)

  **Call shape [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L13637):**

  ```lm2
  number.float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

  Source: [softfloat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-235) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f724c59f96d68642).

  <a id="reading-method-capi_f724c59f96d68642"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13643)

  **Call shape [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13643):**

  ```lm2
  number.float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-238) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7989ee3a62904c78).

  <a id="reading-method-capi_7989ee3a62904c78"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13649)

  **Call shape [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13649):**

  ```lm2
  number.float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

  Source: [softfloat.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-236) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3fa1483a4dbf58de).

  <a id="reading-method-capi_3fa1483a4dbf58de"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13655)

  **Call shape [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13655):**

  ```lm2
  number.float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-239) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13619) · [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8e42d57607521465).

  <a id="reading-method-capi_8e42d57607521465"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-arithmetic"></a>
## Arithmetic

SoftFloat rounding mode and exception flags belong to its software arithmetic. After a calculation, flags indicate conditions such as an inexact result, overflow or division by zero.


<a id="family-f80-3"></a>
### Extended 80-bit format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number.float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14514)

  **Call shape [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14514):**

  ```lm2
  number.float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45) · [extF80M_add.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-86)

  Source: [softfloat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-294) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_94277bf8aba65950).

  <a id="reading-method-capi_94277bf8aba65950"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14521)

  **Call shape [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14521):**

  ```lm2
  number.float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47) · [extF80M_div.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-58)

  Source: [softfloat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-297) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_db92bdb30b64849a).

  <a id="reading-method-capi_db92bdb30b64849a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14528)

  **Call shape [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14528):**

  ```lm2
  number.float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47) · [extF80M_mul.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-58)

  Source: [softfloat.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-296) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56152a505740c0f5).

  <a id="reading-method-capi_56152a505740c0f5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14535)

  **Call shape [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14535):**

  ```lm2
  number.float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47) · [extF80M_rem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-58)

  Source: [softfloat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-298) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60d73e88105d0653).

  <a id="reading-method-capi_60d73e88105d0653"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14542)

  **Call shape [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14542):**

  ```lm2
  number.float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45) · [extF80M_sub.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-86)

  Source: [softfloat.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-295) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4e8658ddc100e61).

  <a id="reading-method-capi_f4e8658ddc100e61"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13031)

  **Call shape [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13031):**

  ```lm2
  number.float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2c57de8a60a96b38"></a>
  **LMX example · `extF80_add`**

  Collect the inputs of `extF80_add` in one method description.

  ```lm2
  ReadExtF80Add:
      inputExtFloat80T1 :number.float\softfloat\extFloat80_t
      inputExtFloat80T2 :number.float\softfloat\extFloat80_t
      return: number.float\softfloat\extFloat80_t
      run:
          return: number.float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
  ```

  Calling `run` yields a `extFloat80_t` value that another method of the same input type can receive.

  **C implementation:** [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

  Source: [softfloat.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-265) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13025) · [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2c57de8a60a96b38).

  <a id="reading-method-capi_2c57de8a60a96b38"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13037)

  **Call shape [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13037):**

  ```lm2
  number.float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

  Source: [softfloat.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-268) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13025) · [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_02c7fee9df80acbe).

  <a id="reading-method-capi_02c7fee9df80acbe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13043)

  **Call shape [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13043):**

  ```lm2
  number.float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

  Source: [softfloat.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-267) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13025) · [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bbdda61bdb64d6aa).

  <a id="reading-method-capi_bbdda61bdb64d6aa"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13049)

  **Call shape [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13049):**

  ```lm2
  number.float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

  Source: [softfloat.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-269) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13025) · [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_32b5b9b54c923e1c).

  <a id="reading-method-capi_32b5b9b54c923e1c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13055)

  **Call shape [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13055):**

  ```lm2
  number.float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

  Source: [softfloat.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-266) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13025) · [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e45a72ced8c7af0f).

  <a id="reading-method-capi_e45a72ced8c7af0f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f128-3"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3`, `arg4` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number.float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14702)

  **Call shape [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14702):**

  ```lm2
  number.float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46) · [f128M_add.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-84)

  Source: [softfloat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-353) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14695) · [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4a5d22ceae5fac7e).

  <a id="reading-method-capi_4a5d22ceae5fac7e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14709)

  **Call shape [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14709):**

  ```lm2
  number.float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47) · [f128M_div.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-57)

  Source: [softfloat.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-360) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14695) · [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_27187426189e1c3d).

  <a id="reading-method-capi_27187426189e1c3d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14716)

  **Call shape [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14716):**

  ```lm2
  number.float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47) · [f128M_mul.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-57)

  Source: [softfloat.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-355) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14695) · [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_388180e5480360b7).

  <a id="reading-method-capi_388180e5480360b7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14690)

  **Call shape [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14690):**

  ```lm2
  number.float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45) · [f128M_mulAdd.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-73)

  Source: [softfloat.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-357) · [LMX adapter: number.lm2:14682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14682) · [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_64d66187fe2ef2b8).

  <a id="reading-method-capi_64d66187fe2ef2b8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14723)

  **Call shape [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14723):**

  ```lm2
  number.float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47) · [f128M_rem.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-57)

  Source: [softfloat.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-361) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14695) · [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cd5109b49ce58b90).

  <a id="reading-method-capi_cd5109b49ce58b90"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14730)

  **Call shape [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14730):**

  ```lm2
  number.float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46) · [f128M_sub.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-84)

  Source: [softfloat.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-354) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14695) · [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2e028c130dffa245).

  <a id="reading-method-capi_2e028c130dffa245"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L13160)

  **Call shape [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L13160):**

  ```lm2
  number.float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_e70e656bfc1fd2cc"></a>
  **LMX example · `f128_add`**

  Collect the inputs of `f128_add` in one method description.

  ```lm2
  ReadF128Add:
      inputFloat128T1 :number.float\softfloat\float128_t
      inputFloat128T2 :number.float\softfloat\float128_t
      return: number.float\softfloat\float128_t
      run:
          return: number.float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
  ```

  Calling `run` yields a `float128_t` value that another method of the same input type can receive.

  **C implementation:** [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

  Source: [softfloat.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-325) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13154) · [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e70e656bfc1fd2cc).

  <a id="reading-method-capi_e70e656bfc1fd2cc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L13166)

  **Call shape [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L13166):**

  ```lm2
  number.float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

  Source: [softfloat.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-329) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13154) · [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1157ef3729ce03f4).

  <a id="reading-method-capi_1157ef3729ce03f4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13172)

  **Call shape [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13172):**

  ```lm2
  number.float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

  Source: [softfloat.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-327) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13154) · [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bf405d39bea7a8d2).

  <a id="reading-method-capi_bf405d39bea7a8d2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13195)

  **Call shape [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13195):**

  ```lm2
  number.float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-328) · [LMX adapter: number.lm2:13188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13188) · [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_73c59907436a802e).

  <a id="reading-method-capi_73c59907436a802e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13178)

  **Call shape [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13178):**

  ```lm2
  number.float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

  Source: [softfloat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-330) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13154) · [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38b5224be755b261).

  <a id="reading-method-capi_38b5224be755b261"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13184)

  **Call shape [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13184):**

  ```lm2
  number.float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

  Source: [softfloat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-326) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13154) · [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_49b20d79936d47eb).

  <a id="reading-method-capi_49b20d79936d47eb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f16-3"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number.float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L13300)

  **Call shape [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L13300):**

  ```lm2
  number.float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5480714c999883ca"></a>
  **LMX example · `f16_add`**

  Collect the inputs of `f16_add` in one method description.

  ```lm2
  ReadF16Add:
      inputFloat16T1 :number.float\softfloat\float16_t
      inputFloat16T2 :number.float\softfloat\float16_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

  Source: [softfloat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-157) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13294) · [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5480714c999883ca).

  <a id="reading-method-capi_5480714c999883ca"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L13306)

  **Call shape [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L13306):**

  ```lm2
  number.float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

  Source: [softfloat.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-161) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13294) · [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5d3c905956ae4dcc).

  <a id="reading-method-capi_5d3c905956ae4dcc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13312)

  **Call shape [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13312):**

  ```lm2
  number.float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

  Source: [softfloat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-159) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13294) · [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_840d3e110aae4c0b).

  <a id="reading-method-capi_840d3e110aae4c0b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13335)

  **Call shape [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13335):**

  ```lm2
  number.float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-160) · [LMX adapter: number.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13328) · [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_644e0c15c30540a4).

  <a id="reading-method-capi_644e0c15c30540a4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13318)

  **Call shape [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13318):**

  ```lm2
  number.float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

  Source: [softfloat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-162) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13294) · [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_432477f7a1b7ed24).

  <a id="reading-method-capi_432477f7a1b7ed24"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13324)

  **Call shape [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13324):**

  ```lm2
  number.float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

  Source: [softfloat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-158) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13294) · [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eedc30f6086699d9).

  <a id="reading-method-capi_eedc30f6086699d9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f32-3"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number.float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L13440)

  **Call shape [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L13440):**

  ```lm2
  number.float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_1c243ee297004c7e"></a>
  **LMX example · `f32_add`**

  Collect the inputs of `f32_add` in one method description.

  ```lm2
  ReadF32Add:
      inputFloat32T1 :number.float\softfloat\float32_t
      inputFloat32T2 :number.float\softfloat\float32_t
      return: number.float\softfloat\float32_t
      run:
          return: number.float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
  ```

  Calling `run` yields a `float32_t` value that another method of the same input type can receive.

  **C implementation:** [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

  Source: [softfloat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-192) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13434) · [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1c243ee297004c7e).

  <a id="reading-method-capi_1c243ee297004c7e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L13446)

  **Call shape [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L13446):**

  ```lm2
  number.float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

  Source: [softfloat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-196) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13434) · [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_906bc918952e7d7c).

  <a id="reading-method-capi_906bc918952e7d7c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13452)

  **Call shape [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13452):**

  ```lm2
  number.float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

  Source: [softfloat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-194) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13434) · [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6610eaaa4e6c7374).

  <a id="reading-method-capi_6610eaaa4e6c7374"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13475)

  **Call shape [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13475):**

  ```lm2
  number.float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-195) · [LMX adapter: number.lm2:13468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13468) · [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_134c0c119f596a27).

  <a id="reading-method-capi_134c0c119f596a27"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13458)

  **Call shape [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13458):**

  ```lm2
  number.float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

  Source: [softfloat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-197) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13434) · [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38a8e6fe8acdfb48).

  <a id="reading-method-capi_38a8e6fe8acdfb48"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13464)

  **Call shape [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13464):**

  ```lm2
  number.float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

  Source: [softfloat.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-193) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13434) · [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_59569f001979613b).

  <a id="reading-method-capi_59569f001979613b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-f64-3"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number.float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L13580)

  **Call shape [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L13580):**

  ```lm2
  number.float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_6be15be8fda95332"></a>
  **LMX example · `f64_add`**

  Collect the inputs of `f64_add` in one method description.

  ```lm2
  ReadF64Add:
      inputFloat64T1 :number.float\softfloat\float64_t
      inputFloat64T2 :number.float\softfloat\float64_t
      return: number.float\softfloat\float64_t
      run:
          return: number.float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
  ```

  Calling `run` yields a `float64_t` value that another method of the same input type can receive.

  **C implementation:** [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

  Source: [softfloat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-227) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13574) · [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6be15be8fda95332).

  <a id="reading-method-capi_6be15be8fda95332"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

  <a id="scenario-more_science_ieee_addition_flags"></a>
  **Exact addition and IEEE 754 rounding flags**

  Add 1.5 and 2.25 in software binary64. Then add 1 and 2⁻⁵³ with nearest-even rounding: this is exactly halfway between adjacent values.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_softfloat.lm2"

  IeeeAdditionFlags:
      return: int
      run:
          uint_fast8_t:
              old_mode := numeric_extra_softfloat.roundingMode()
              old_flags := numeric_extra_softfloat.exceptionFlags()
          numeric_extra_softfloat.setRoundingMode(numeric_extra_softfloat.roundToNearestEven())
          numeric_extra_softfloat.setExceptionFlags(0)
          number.float\softfloat\float64_t: a b
          a\v := 0x3ff8000000000000
          b\v := 0x4002000000000000
          sum :number.float\softfloat\float64_t number.float\f64_add(a b)
          standard.assert(sum\v = 0x400e000000000000 && numeric_extra_softfloat.exceptionFlags() = 0)
          a\v := 0x3ff0000000000000
          b\v := 0x3ca0000000000000
          sum := number.float\f64_add(a b)
          standard.assert(sum\v = a\v && numeric_extra_softfloat.exceptionFlags() = numeric_extra_softfloat.inexactFlag())
          numeric_extra_softfloat.setRoundingMode(old_mode)
          numeric_extra_softfloat.setExceptionFlags(old_flags)
          standard.puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
          return: 0
  ```

  The first sum is 3.75 with no exceptions. The second rounds to 1 and sets Inexact; restore the previous rounding mode and flags afterward.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=en&ref=main#line-1)

- [`number.float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L13586)

  **Call shape [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L13586):**

  ```lm2
  number.float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

  Source: [softfloat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-231) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13574) · [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d4957181f28596f8).

  <a id="reading-method-capi_d4957181f28596f8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13592)

  **Call shape [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13592):**

  ```lm2
  number.float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

  Source: [softfloat.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-229) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13574) · [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9420b1b8c354b179).

  <a id="reading-method-capi_9420b1b8c354b179"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13615)

  **Call shape [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13615):**

  ```lm2
  number.float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-230) · [LMX adapter: number.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13608) · [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d1e7aa96cf23a65d).

  <a id="reading-method-capi_d1e7aa96cf23a65d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13598)

  **Call shape [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13598):**

  ```lm2
  number.float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

  Source: [softfloat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-232) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13574) · [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8aa8e33ed3f113fd).

  <a id="reading-method-capi_8aa8e33ed3f113fd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13604)

  **Call shape [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13604):**

  ```lm2
  number.float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

  Source: [softfloat.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-228) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13574) · [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1b5a96a2a6076c40).

  <a id="reading-method-capi_1b5a96a2a6076c40"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Number whose square root is computed. |
| `arg2` | Output representation in `extF80M_sqrt` and `f128M_sqrt`; other forms return the value directly. |

- [`number.float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14553)

  **Call shape [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14553):**

  ```lm2
  number.float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46) · [extF80M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-55)

  Source: [softfloat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-299) · [LMX adapter: number.lm2:14547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14547) · [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6e187ecc809b35af).

  <a id="reading-method-capi_6e187ecc809b35af"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13021)

  **Call shape [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13021):**

  ```lm2
  number.float\softfloat\extF80_sqrt(input_arg1)
  ```

  **C implementation:** [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-270) · [LMX adapter: number.lm2:13016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13016) · [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60b84e9cfac9b587).

  <a id="reading-method-capi_60b84e9cfac9b587"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14752)

  **Call shape [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14752):**

  ```lm2
  number.float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46) · [f128M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-55)

  Source: [softfloat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-362) · [LMX adapter: number.lm2:14746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14746) · [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c9458016fc81db43).

  <a id="reading-method-capi_c9458016fc81db43"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13150)

  **Call shape [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13150):**

  ```lm2
  number.float\softfloat\f128_sqrt(input_arg1)
  ```

  **C implementation:** [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-331) · [LMX adapter: number.lm2:13145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13145) · [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ff6f7af24468277).

  <a id="reading-method-capi_5ff6f7af24468277"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13290)

  **Call shape [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13290):**

  ```lm2
  number.float\softfloat\f16_sqrt(input_arg1)
  ```

  <a id="worked-capi_6c9d879d129b7849"></a>
  **LMX example · `f16_sqrt`**

  Collect the inputs of `f16_sqrt` in one method description.

  ```lm2
  ReadF16Sqrt:
      inputFloat16T1 :number.float\softfloat\float16_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f16_sqrt(inputFloat16T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

  Source: [softfloat.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-163) · [LMX adapter: number.lm2:13285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13285) · [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c9d879d129b7849).

  <a id="reading-method-capi_6c9d879d129b7849"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13430)

  **Call shape [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13430):**

  ```lm2
  number.float\softfloat\f32_sqrt(input_arg1)
  ```

  **C implementation:** [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-198) · [LMX adapter: number.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13425) · [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_da15f789be9e1d22).

  <a id="reading-method-capi_da15f789be9e1d22"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`number.float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13570)

  **Call shape [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13570):**

  ```lm2
  number.float\softfloat\f64_sqrt(input_arg1)
  ```

  **C implementation:** [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-233) · [LMX adapter: number.lm2:13565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13565) · [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f43747a304a4ec1f).

  <a id="reading-method-capi_f43747a304a4ec1f"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `arg1` — IEEE 754 flag bitmask added to the current SoftFloat exception state.

- [`number.float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15122)

  ---------------------------------------------------------------------------- | Raises the exceptions specified by `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Call shape [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15122):**

  ```lm2
  number.float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  <a id="worked-capi_6c03e5dc42ae5b4e"></a>
  **LMX example · `softfloat_raiseFlags`**

  Count calls to `softfloat_raiseFlags` while processing the next item.

  ```lm2
  if: hasItem
      number.float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [softfloat_raiseFlags.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-46)

  Source: [softfloat_raiseFlags.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-40) · [softfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:15115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c03e5dc42ae5b4e).

  <a id="reading-method-capi_6c03e5dc42ae5b4e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

[All operator groups](../operators.en.md)
