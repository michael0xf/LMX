# Floating-point numbers

Floating-point numbers — the Berkeley SoftFloat and FP16 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\float`.

These operations use explicit binary formats: binary16, binary32, binary64, extended 80-bit and binary128. An argument holds the encoding of a number in its format. The `fp16_ieee` conversions use IEEE binary16, while `fp16_alt` uses ARM's alternative 16-bit format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FP16 | [Help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13174) | IEEE and ARM alternative half-precision conversions. |
| Berkeley SoftFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13275) | Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases. |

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

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14954)

  **Call shape [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14954):**

  ```lm2
  number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [extF80M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-62)

  Source: [softfloat.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-292) · [LMX adapter: number.lm2:14944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14944) · [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1002d6d4221d7474).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14886)

  **Call shape [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14886):**

  ```lm2
  number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46) · [extF80M_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-290) · [LMX adapter: number.lm2:14880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14880) · [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0f856cf795768cc3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15236)

  **Call shape [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15236):**

  ```lm2
  number\float\softfloat\extF80M_to_f16(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46) · [extF80M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-55)

  Source: [softfloat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-287) · [LMX adapter: number.lm2:15231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15231) · [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fddd1b965fde99e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15245)

  **Call shape [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15245):**

  ```lm2
  number\float\softfloat\extF80M_to_f32(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46) · [extF80M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-55)

  Source: [softfloat.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-288) · [LMX adapter: number.lm2:15240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15240) · [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f73e8cd9ef67150f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15254)

  **Call shape [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15254):**

  ```lm2
  number\float\softfloat\extF80M_to_f64(input_arg1)
  ```

  **C implementation — source variants:** [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46) · [extF80M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-55)

  Source: [softfloat.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-289) · [LMX adapter: number.lm2:15249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15249) · [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3a52bcc6461a1d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14900)

  **Call shape [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14900):**

  ```lm2
  number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [extF80M_to_i32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-58)

  Source: [softfloat.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-281) · [LMX adapter: number.lm2:14891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14891) · [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f2b0b61dd1bb3d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14791)

  **Call shape [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14791):**

  ```lm2
  number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [extF80M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-285) · [LMX adapter: number.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14784) · [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_479160f805fe7565).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14913)

  **Call shape [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14913):**

  ```lm2
  number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [extF80M_to_i64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-58)

  Source: [softfloat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-282) · [LMX adapter: number.lm2:14904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14904) · [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3494e5a8f4002ac5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14802)

  **Call shape [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14802):**

  ```lm2
  number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [extF80M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-286) · [LMX adapter: number.lm2:14795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14795) · [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fbbe1d1c470c333).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14926)

  **Call shape [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14926):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [extF80M_to_ui32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-58)

  Source: [softfloat.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-279) · [LMX adapter: number.lm2:14917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14917) · [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dc14c34e1eedc9d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14813)

  **Call shape [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14813):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [extF80M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-283) · [LMX adapter: number.lm2:14806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14806) · [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3bdf9cfce9935cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14939)

  **Call shape [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14939):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [extF80M_to_ui64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-58)

  Source: [softfloat.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-280) · [LMX adapter: number.lm2:14930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14930) · [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f610bb96bf8609d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14824)

  **Call shape [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14824):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [extF80M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-284) · [LMX adapter: number.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14817) · [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_951a27482d72f6be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14173)

  **Call shape [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14173):**

  ```lm2
  number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

  Source: [softfloat.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-264) · [LMX adapter: number.lm2:14164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14164) · [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9b12329295901522).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13378)

  **Call shape [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13378):**

  ```lm2
  number\float\softfloat\extF80_to_f128(input_arg1)
  ```

  **C implementation:** [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-263) · [LMX adapter: number.lm2:13373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13373) · [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e3c8db0562c27d1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13387)

  **Call shape [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13387):**

  ```lm2
  number\float\softfloat\extF80_to_f16(input_arg1)
  ```

  <a id="worked-capi_ee6225fb6690d562"></a>
  **LMX example · `extF80_to_f16`**

  Collect the inputs of `extF80_to_f16` in one method description.

  ```lm2
  ReadExtF80ToF16:
      number\float\softfloat\extFloat80_t: inputExtFloat80T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\extF80_to_f16(inputExtFloat80T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-260) · [LMX adapter: number.lm2:13382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13382) · [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee6225fb6690d562).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13396)

  **Call shape [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13396):**

  ```lm2
  number\float\softfloat\extF80_to_f32(input_arg1)
  ```

  **C implementation:** [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-261) · [LMX adapter: number.lm2:13391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13391) · [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74c51d8a56a4db89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13405)

  **Call shape [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13405):**

  ```lm2
  number\float\softfloat\extF80_to_f64(input_arg1)
  ```

  **C implementation:** [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-262) · [LMX adapter: number.lm2:13400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13400) · [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b34b4a89521e94b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14186)

  **Call shape [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14186):**

  ```lm2
  number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

  Source: [softfloat.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-254) · [LMX adapter: number.lm2:14177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14177) · [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e49cbd5044ea73e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14126)

  **Call shape [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14126):**

  ```lm2
  number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-258) · [LMX adapter: number.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14119) · [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9f9363ccebc9918d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14199)

  **Call shape [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14199):**

  ```lm2
  number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

  Source: [softfloat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-255) · [LMX adapter: number.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14190) · [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4af99881e5570623).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14137)

  **Call shape [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14137):**

  ```lm2
  number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-259) · [LMX adapter: number.lm2:14130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14130) · [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_55a2c4313a72ae71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14212)

  **Call shape [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14212):**

  ```lm2
  number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

  Source: [softfloat.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-252) · [LMX adapter: number.lm2:14203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14203) · [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7be9f46360556049).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14148)

  **Call shape [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14148):**

  ```lm2
  number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-256) · [LMX adapter: number.lm2:14141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14141) · [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9dcfba27417bd69a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14225)

  **Call shape [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14225):**

  ```lm2
  number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

  Source: [softfloat.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-253) · [LMX adapter: number.lm2:14216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14216) · [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5c42ca9c97b4b34e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159)

  **Call shape [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159):**

  ```lm2
  number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-257) · [LMX adapter: number.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14152) · [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_444b15c67f4f881e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L15142)

  **Call shape [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L15142):**

  ```lm2
  number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [f128M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-62)

  Source: [softfloat.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-352) · [LMX adapter: number.lm2:15132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15132) · [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cf3c9892d0592494).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15063)

  **Call shape [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15063):**

  ```lm2
  number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46) · [f128M_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-351) · [LMX adapter: number.lm2:15057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15057) · [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e4dce6287b99599c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15313)

  **Call shape [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15313):**

  ```lm2
  number\float\softfloat\f128M_to_f16(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46) · [f128M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-55)

  Source: [softfloat.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-348) · [LMX adapter: number.lm2:15308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15308) · [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fe112ec86e2f1854).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15322)

  **Call shape [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15322):**

  ```lm2
  number\float\softfloat\f128M_to_f32(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46) · [f128M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-55)

  Source: [softfloat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-349) · [LMX adapter: number.lm2:15317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15317) · [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb14305637199b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15331)

  **Call shape [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15331):**

  ```lm2
  number\float\softfloat\f128M_to_f64(input_arg1)
  ```

  **C implementation — source variants:** [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46) · [f128M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-55)

  Source: [softfloat.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-350) · [LMX adapter: number.lm2:15326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15326) · [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_615a7a184f1fcd3c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L15088)

  **Call shape [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L15088):**

  ```lm2
  number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [f128M_to_i32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-57)

  Source: [softfloat.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-342) · [LMX adapter: number.lm2:15079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15079) · [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b40a4221f0c1f748).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14966)

  **Call shape [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14966):**

  ```lm2
  number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [f128M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-346) · [LMX adapter: number.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14959) · [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56869a0fb2313354).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L15101)

  **Call shape [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L15101):**

  ```lm2
  number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [f128M_to_i64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-57)

  Source: [softfloat.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-343) · [LMX adapter: number.lm2:15092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15092) · [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea172e43efc039f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14977)

  **Call shape [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14977):**

  ```lm2
  number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [f128M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-347) · [LMX adapter: number.lm2:14970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14970) · [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeadbaa9f5e38b21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L15114)

  **Call shape [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L15114):**

  ```lm2
  number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [f128M_to_ui32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-57)

  Source: [softfloat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-340) · [LMX adapter: number.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15105) · [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_114faffd429aa6bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14988)

  **Call shape [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14988):**

  ```lm2
  number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [f128M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-344) · [LMX adapter: number.lm2:14981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14981) · [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de0a220ec2b84f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L15127)

  **Call shape [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L15127):**

  ```lm2
  number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [f128M_to_ui64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-57)

  Source: [softfloat.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-341) · [LMX adapter: number.lm2:15118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15118) · [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9db65facb3c89e48).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14999)

  **Call shape [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14999):**

  ```lm2
  number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [f128M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-55)

  Source: [softfloat.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-345) · [LMX adapter: number.lm2:14992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14992) · [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fda389957813416).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14284)

  **Call shape [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14284):**

  ```lm2
  number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

  Source: [softfloat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-324) · [LMX adapter: number.lm2:14275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14275) · [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c4b78dec8c708a76).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13530)

  **Call shape [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13530):**

  ```lm2
  number\float\softfloat\f128_to_extF80(input_arg1)
  ```

  **C implementation:** [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-323) · [LMX adapter: number.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13525) · [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75099c018224a30c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13539)

  **Call shape [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13539):**

  ```lm2
  number\float\softfloat\f128_to_f16(input_arg1)
  ```

  <a id="worked-capi_1cba2a4a0bb6c817"></a>
  **LMX example · `f128_to_f16`**

  Collect the inputs of `f128_to_f16` in one method description.

  ```lm2
  ReadF128ToF16:
      number\float\softfloat\float128_t: inputFloat128T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f128_to_f16(inputFloat128T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-320) · [LMX adapter: number.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13534) · [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1cba2a4a0bb6c817).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13548)

  **Call shape [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13548):**

  ```lm2
  number\float\softfloat\f128_to_f32(input_arg1)
  ```

  **C implementation:** [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-321) · [LMX adapter: number.lm2:13543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13543) · [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_538a348f4e11022f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13557)

  **Call shape [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13557):**

  ```lm2
  number\float\softfloat\f128_to_f64(input_arg1)
  ```

  **C implementation:** [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-322) · [LMX adapter: number.lm2:13552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13552) · [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bca971257a2f4c7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14297)

  **Call shape [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14297):**

  ```lm2
  number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-314) · [LMX adapter: number.lm2:14288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14288) · [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c26d786613038bba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14237)

  **Call shape [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14237):**

  ```lm2
  number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-318) · [LMX adapter: number.lm2:14230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14230) · [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_82c6dfae1e837a3b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14310)

  **Call shape [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14310):**

  ```lm2
  number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-315) · [LMX adapter: number.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14301) · [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c51bbf6ac76cfb0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14248)

  **Call shape [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14248):**

  ```lm2
  number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-319) · [LMX adapter: number.lm2:14241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14241) · [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_03015f5808cacba7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14323)

  **Call shape [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14323):**

  ```lm2
  number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

  Source: [softfloat.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-312) · [LMX adapter: number.lm2:14314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14314) · [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_be678feda884549a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14259)

  **Call shape [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14259):**

  ```lm2
  number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-316) · [LMX adapter: number.lm2:14252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14252) · [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ff7fd6ecdfdfdff5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14336)

  **Call shape [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14336):**

  ```lm2
  number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

  Source: [softfloat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-313) · [LMX adapter: number.lm2:14327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14327) · [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeeabac9cea86602).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14270)

  **Call shape [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14270):**

  ```lm2
  number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-317) · [LMX adapter: number.lm2:14263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14263) · [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_166b74eb3ea18aa4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |
| `h`, `f`, `encoded`, `value` | fp16 input is a 16-bit encoding or float32 value. The `ieee` and `alt` families use their respective 16-bit formats. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14417)

  **Call shape [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14417):**

  ```lm2
  number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-156) · [LMX adapter: number.lm2:14408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14408) · [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_febe3b1bfaf41f4f).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13682)

  **Call shape [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13682):**

  ```lm2
  number\float\softfloat\f16_to_extF80(input_arg1)
  ```

  **C implementation:** [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-151) · [LMX adapter: number.lm2:13677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13677) · [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dfc4ff11c45061d1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14392)

  **Call shape [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14392):**

  ```lm2
  number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46) · [f16_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-154) · [LMX adapter: number.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14386) · [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6f7e94b216025de0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13691)

  **Call shape [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13691):**

  ```lm2
  number\float\softfloat\f16_to_f128(input_arg1)
  ```

  **C implementation:** [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-152) · [LMX adapter: number.lm2:13686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13686) · [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3aed9e2361e75396).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14403)

  **Call shape [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14403):**

  ```lm2
  number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46) · [f16_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-155) · [LMX adapter: number.lm2:14397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14397) · [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_addf765250d37a86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13700)

  **Call shape [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13700):**

  ```lm2
  number\float\softfloat\f16_to_f32(input_arg1)
  ```

  **C implementation:** [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-148) · [LMX adapter: number.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13695) · [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_37a8588cd062157d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13709)

  **Call shape [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13709):**

  ```lm2
  number\float\softfloat\f16_to_f64(input_arg1)
  ```

  **C implementation:** [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-149) · [LMX adapter: number.lm2:13704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13704) · [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5cf6d280930e7ffd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14430)

  **Call shape [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14430):**

  ```lm2
  number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-142) · [LMX adapter: number.lm2:14421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14421) · [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e47e41f55af57379).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14348)

  **Call shape [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14348):**

  ```lm2
  number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-146) · [LMX adapter: number.lm2:14341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14341) · [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aafbfef62f72b831).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14443)

  **Call shape [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14443):**

  ```lm2
  number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-143) · [LMX adapter: number.lm2:14434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14434) · [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_652e1bb744d6692f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14359)

  **Call shape [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14359):**

  ```lm2
  number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-147) · [LMX adapter: number.lm2:14352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14352) · [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eec5038a3ae861d2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14456)

  **Call shape [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14456):**

  ```lm2
  number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-140) · [LMX adapter: number.lm2:14447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14447) · [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a798365d89d4c60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14370)

  **Call shape [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14370):**

  ```lm2
  number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-144) · [LMX adapter: number.lm2:14363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14363) · [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_18fc02fb3415981c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14469)

  **Call shape [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14469):**

  ```lm2
  number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-141) · [LMX adapter: number.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14460) · [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_056677fc1f126126).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14381)

  **Call shape [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14381):**

  ```lm2
  number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-145) · [LMX adapter: number.lm2:14374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14374) · [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a84325ff4a13c28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13184)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

  **Call shape [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13184):**

  ```lm2
  number\float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

  Source: [fp16.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-487) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177) · [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_787b339a01eaeb12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:494 (fp16: fp16_alt_from_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13250)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13250):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation doesn't use any floating-point operations.

  </details>

  **Implementation in header:** [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

  Source: [fp16.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-313) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243) · [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e9c66d559c0d3541).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:319 (fp16: fp16_alt_to_fp32_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13232)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13232):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

  Source: [fp16.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-385) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225) · [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_d4fe9dfd00889900).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:392 (fp16: fp16_alt_to_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13191)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

  **Call shape [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13191):**

  ```lm2
  number\float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

  Source: [fp16.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-249) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177) · [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e913ebfed223b8ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:256 (fp16: fp16_ieee_from_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13177)

  <a id="scenario-more_science_half_precision_storage"></a>
  **Storing a sample in half precision**

  Pack the sample 1.5 into the 16-bit IEEE 754 binary16 format and restore it to float. This value is exactly representable in both formats.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  HalfPrecisionStorage:
      return: int
      run:
          uint16_t: stored := number\float\fp16_ieee_from_fp32_value(1.5)
          float: restored := number\float\fp16_ieee_to_fp32_value(stored)
          Standard\assert(stored = 0x3E00)
          Standard\assert(restored = 1.5)
          Standard\puts("binary16 = 0x3E00; restored = 1.5")
          return: 0
  ```

  Its binary16 code is 0x3E00 and the restored sample is 1.5. The checks cover both the stored representation and exact recovery for this input.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=en&ref=main#line-1)

- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13257)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13257):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation doesn't use any floating-point operations.

  </details>

  **Implementation in header:** [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

  Source: [fp16.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-27) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243) · [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_28c5f578890d1dbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:33 (fp16: fp16_ieee_to_fp32_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13243)

- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13239)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13239):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  <a id="worked-capi_489e42148ed8b5b6"></a>
  **LMX example · `fp16_ieee_to_fp32_value`**

  Read a 16-bit IEEE 754 pixel value as a float.

  ```lm2
  uint16_t: bits := 0x3800
  float: intensity := number\float\fp16\fp16_ieee_to_fp32_value(bits)
  ```

  The pattern 0x3800 represents 0.5, half of full intensity.

  <details>
  <summary>Details from the library documentation</summary>

  note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
  floating-point operations and bitcasts between integer and floating-point variables.

  </details>

  **Implementation in header:** [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

  Source: [fp16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-108) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225) · [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_489e42148ed8b5b6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:115 (fp16: fp16_ieee_to_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13225)

- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L13200)

  **Call shape [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L13200):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  **C implementation:** [lmx_fp16.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-6)

  Source: [lmx_fp16.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-8) · [LMX adapter: number.lm2:13195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13195)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_116ba00baa7b24a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L13215)

  **Call shape [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L13215):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  **C implementation:** [lmx_fp16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-5)

  Source: [lmx_fp16.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-7) · [LMX adapter: number.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_21e753e6992e30af).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L13205)

  **Call shape [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L13205):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  **C implementation:** [lmx_fp16.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-4)

  Source: [lmx_fp16.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-6) · [LMX adapter: number.lm2:13195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13195)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_13a34a69631f0371).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L13221)

  Explicit scalar C entries for header-only FP16; no native half ABI needed.

  **Call shape [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L13221):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  **C implementation:** [lmx_fp16.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-3)

  Source: [lmx_fp16.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-4) · [LMX adapter: number.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13210) · [lmx_fp16.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-5) · [LMX adapter: number.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e39a35e284e54833).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)

<a id="example-capi_e39a35e284e54833"></a>
#### LMX example · `lmx_fp16_ieee_to_float`

The file holds an IEEE binary16 value. Decode bit pattern `0x3E00` as a float.

```lm2
DecodeHalf:
    return: float
    run:
        uint16_t: bits := 0x3E00
        return: number\float\fp16\lmx_fp16_ieee_to_float(bits)
```

The value is 1.5. Converting the pattern as an ordinary integer would produce a different number.

[`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e39a35e284e54833) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L67)

**Practical examples**

- [Storing a sample in half precision](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#scenario-more_science_half_precision_storage)

<a id="family-f32"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14550)

  **Call shape [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14550):**

  ```lm2
  number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-191) · [LMX adapter: number.lm2:14541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14541) · [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4994121b4e3246b2).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13834)

  **Call shape [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13834):**

  ```lm2
  number\float\softfloat\f32_to_extF80(input_arg1)
  ```

  **C implementation:** [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-186) · [LMX adapter: number.lm2:13829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13829) · [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_849c49e7bb0fc719).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14525)

  **Call shape [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14525):**

  ```lm2
  number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46) · [f32_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-189) · [LMX adapter: number.lm2:14519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14519) · [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_66e23123cc04b97a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13843)

  **Call shape [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13843):**

  ```lm2
  number\float\softfloat\f32_to_f128(input_arg1)
  ```

  **C implementation:** [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-187) · [LMX adapter: number.lm2:13838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13838) · [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3e1627ba868a04fc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14536)

  **Call shape [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14536):**

  ```lm2
  number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46) · [f32_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-190) · [LMX adapter: number.lm2:14530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14530) · [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_89df8c77abc0ff83).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13852)

  **Call shape [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13852):**

  ```lm2
  number\float\softfloat\f32_to_f16(input_arg1)
  ```

  <a id="worked-capi_28aad585384401b0"></a>
  **LMX example · `f32_to_f16`**

  Collect the inputs of `f32_to_f16` in one method description.

  ```lm2
  ReadF32ToF16:
      number\float\softfloat\float32_t: inputFloat32T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f32_to_f16(inputFloat32T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-183) · [LMX adapter: number.lm2:13847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13847) · [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28aad585384401b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13861)

  **Call shape [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13861):**

  ```lm2
  number\float\softfloat\f32_to_f64(input_arg1)
  ```

  **C implementation:** [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

  Source: [softfloat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-184) · [LMX adapter: number.lm2:13856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13856) · [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7db3420859b1d046).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14563)

  **Call shape [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14563):**

  ```lm2
  number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-177) · [LMX adapter: number.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14554) · [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0b828faba2b87286).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14481)

  **Call shape [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14481):**

  ```lm2
  number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-181) · [LMX adapter: number.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14474) · [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb69b936060ee4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14576)

  **Call shape [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14576):**

  ```lm2
  number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-178) · [LMX adapter: number.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14567) · [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ddb89d6aa8b44a28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14492)

  **Call shape [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14492):**

  ```lm2
  number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-182) · [LMX adapter: number.lm2:14485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14485) · [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3f52f440eb3a21f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14589)

  **Call shape [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14589):**

  ```lm2
  number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-175) · [LMX adapter: number.lm2:14580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14580) · [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2028477b5d6154df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14503)

  **Call shape [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14503):**

  ```lm2
  number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-179) · [LMX adapter: number.lm2:14496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14496) · [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_98a289244468c645).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14602)

  **Call shape [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14602):**

  ```lm2
  number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-176) · [LMX adapter: number.lm2:14593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14593) · [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d8aa5f118dccb1ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14514)

  **Call shape [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14514):**

  ```lm2
  number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-180) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_236609e67e664ff8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14683)

  **Call shape [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14683):**

  ```lm2
  number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

  Source: [softfloat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-226) · [LMX adapter: number.lm2:14674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14674) · [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4819eb8bf0337227).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13986)

  **Call shape [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13986):**

  ```lm2
  number\float\softfloat\f64_to_extF80(input_arg1)
  ```

  **C implementation:** [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

  Source: [softfloat.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-221) · [LMX adapter: number.lm2:13981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13981) · [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38eafd6b6a8d08af).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14658)

  **Call shape [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14658):**

  ```lm2
  number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46) · [f64_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-55)

  Source: [softfloat.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-224) · [LMX adapter: number.lm2:14652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14652) · [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aca2746ce08ddcac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13995)

  **Call shape [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13995):**

  ```lm2
  number\float\softfloat\f64_to_f128(input_arg1)
  ```

  **C implementation:** [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

  Source: [softfloat.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-222) · [LMX adapter: number.lm2:13990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13990) · [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea491535809c2176).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14669)

  **Call shape [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14669):**

  ```lm2
  number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46) · [f64_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-55)

  Source: [softfloat.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-225) · [LMX adapter: number.lm2:14663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14663) · [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3350cba54d40e24a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14004)

  **Call shape [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14004):**

  ```lm2
  number\float\softfloat\f64_to_f16(input_arg1)
  ```

  <a id="worked-capi_daba76c8b437021a"></a>
  **LMX example · `f64_to_f16`**

  Collect the inputs of `f64_to_f16` in one method description.

  ```lm2
  ReadF64ToF16:
      number\float\softfloat\float64_t: inputFloat64T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f64_to_f16(inputFloat64T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

  Source: [softfloat.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-218) · [LMX adapter: number.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13999) · [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_daba76c8b437021a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14013)

  **Call shape [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14013):**

  ```lm2
  number\float\softfloat\f64_to_f32(input_arg1)
  ```

  **C implementation:** [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

  Source: [softfloat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-219) · [LMX adapter: number.lm2:14008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14008) · [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2469eaac1af29340).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14696)

  **Call shape [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14696):**

  ```lm2
  number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

  Source: [softfloat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-212) · [LMX adapter: number.lm2:14687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14687) · [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b39fc24050b99e8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14614)

  **Call shape [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14614):**

  ```lm2
  number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-216) · [LMX adapter: number.lm2:14607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14607) · [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4c7ece6c702a4992).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14709)

  **Call shape [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14709):**

  ```lm2
  number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

  Source: [softfloat.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-213) · [LMX adapter: number.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14700) · [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_54311251a136ed87).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14625)

  **Call shape [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14625):**

  ```lm2
  number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-217) · [LMX adapter: number.lm2:14618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14618) · [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0970eaa65dfa1645).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14722)

  **Call shape [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14722):**

  ```lm2
  number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

  Source: [softfloat.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-210) · [LMX adapter: number.lm2:14713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14713) · [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_47df121659794e20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14636)

  **Call shape [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14636):**

  ```lm2
  number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-214) · [LMX adapter: number.lm2:14629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14629) · [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bb35110b97238306).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14735)

  **Call shape [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14735):**

  ```lm2
  number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

  Source: [softfloat.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-211) · [LMX adapter: number.lm2:14726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14726) · [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3dff10b9188e7a36).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14647)

  **Call shape [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14647):**

  ```lm2
  number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

  Source: [softfloat.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-215) · [LMX adapter: number.lm2:14640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14640) · [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a3ff5f38ab3dadf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input integer of the indicated signedness and width. |
| `arg2` | In `to_extF80M`/`to_f128M`, output representation storage; other forms return the number by value. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14032)

  **Call shape [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14032):**

  ```lm2
  number\float\softfloat\i32_to_extF80(input_arg1)
  ```

  **C implementation:** [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

  Source: [softfloat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-122) · [LMX adapter: number.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14027) · [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_10b19992bd17699f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14746)

  **Call shape [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14746):**

  ```lm2
  number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44) · [i32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-125) · [LMX adapter: number.lm2:14740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14740) · [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fcb4719d2ce6005d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14041)

  **Call shape [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14041):**

  ```lm2
  number\float\softfloat\i32_to_f128(input_arg1)
  ```

  **C implementation:** [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-123) · [LMX adapter: number.lm2:14036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14036) · [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5af0a93eec380674).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14757)

  **Call shape [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14757):**

  ```lm2
  number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44) · [i32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-126) · [LMX adapter: number.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14751) · [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_df25cf787b40def7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14050)

  **Call shape [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14050):**

  ```lm2
  number\float\softfloat\i32_to_f16(input_arg1)
  ```

  <a id="worked-capi_22bda176c9691dbc"></a>
  **LMX example · `i32_to_f16`**

  Collect the inputs of `i32_to_f16` in one method description.

  ```lm2
  ReadI32ToF16:
      int32_t: inputInt32T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\i32_to_f16(inputInt32T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

  Source: [softfloat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-118) · [LMX adapter: number.lm2:14045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14045) · [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_22bda176c9691dbc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14059)

  **Call shape [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14059):**

  ```lm2
  number\float\softfloat\i32_to_f32(input_arg1)
  ```

  **C implementation:** [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

  Source: [softfloat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-119) · [LMX adapter: number.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14054) · [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ed3a4857704fb89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14068)

  **Call shape [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14068):**

  ```lm2
  number\float\softfloat\i32_to_f64(input_arg1)
  ```

  **C implementation:** [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

  Source: [softfloat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-120) · [LMX adapter: number.lm2:14063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14063) · [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a08f820bca338b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14078)

  **Call shape [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14078):**

  ```lm2
  number\float\softfloat\i64_to_extF80(input_arg1)
  ```

  **C implementation:** [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

  Source: [softfloat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-131) · [LMX adapter: number.lm2:14073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14073) · [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f78e2183c87fc9ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14768)

  **Call shape [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14768):**

  ```lm2
  number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44) · [i64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-134) · [LMX adapter: number.lm2:14762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14762) · [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5863428645b2266f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14087)

  **Call shape [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14087):**

  ```lm2
  number\float\softfloat\i64_to_f128(input_arg1)
  ```

  **C implementation:** [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-132) · [LMX adapter: number.lm2:14082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14082) · [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7c4d4013721787be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14779)

  **Call shape [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14779):**

  ```lm2
  number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44) · [i64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-135) · [LMX adapter: number.lm2:14773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14773) · [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_42151f4d9d1e3575).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14096)

  **Call shape [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14096):**

  ```lm2
  number\float\softfloat\i64_to_f16(input_arg1)
  ```

  **C implementation:** [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

  Source: [softfloat.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-127) · [LMX adapter: number.lm2:14091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14091) · [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_032dcfbe10dfe46c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14105)

  **Call shape [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14105):**

  ```lm2
  number\float\softfloat\i64_to_f32(input_arg1)
  ```

  **C implementation:** [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

  Source: [softfloat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-128) · [LMX adapter: number.lm2:14100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14100) · [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_081060c4cf847de7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14114)

  **Call shape [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14114):**

  ```lm2
  number\float\softfloat\i64_to_f64(input_arg1)
  ```

  **C implementation:** [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

  Source: [softfloat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-129) · [LMX adapter: number.lm2:14109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14109) · [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a54e23e7563eaa6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15350)

  **Call shape [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15350):**

  ```lm2
  number\float\softfloat\ui32_to_extF80(input_arg1)
  ```

  **C implementation:** [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

  Source: [softfloat.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-104) · [LMX adapter: number.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15345) · [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_722ab3432edc31dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15153)

  **Call shape [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15153):**

  ```lm2
  number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44) · [ui32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-107) · [LMX adapter: number.lm2:15147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15147) · [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_282ff5ae017532f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15359)

  **Call shape [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15359):**

  ```lm2
  number\float\softfloat\ui32_to_f128(input_arg1)
  ```

  **C implementation:** [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-105) · [LMX adapter: number.lm2:15354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15354) · [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b2a4324e0d66d0a3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15164)

  **Call shape [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15164):**

  ```lm2
  number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44) · [ui32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-108) · [LMX adapter: number.lm2:15158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15158) · [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee11b7af19d433fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15368)

  **Call shape [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15368):**

  ```lm2
  number\float\softfloat\ui32_to_f16(input_arg1)
  ```

  **C implementation:** [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

  Source: [softfloat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-100) · [LMX adapter: number.lm2:15363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15363) · [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8bfbdb6e8f845964).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15377)

  **Call shape [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15377):**

  ```lm2
  number\float\softfloat\ui32_to_f32(input_arg1)
  ```

  **C implementation:** [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

  Source: [softfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-101) · [LMX adapter: number.lm2:15372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15372) · [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_99742a7a9cfc8820).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15386)

  **Call shape [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15386):**

  ```lm2
  number\float\softfloat\ui32_to_f64(input_arg1)
  ```

  **C implementation:** [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

  Source: [softfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-102) · [LMX adapter: number.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15381) · [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_52f05f046b9e3296).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15396)

  **Call shape [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15396):**

  ```lm2
  number\float\softfloat\ui64_to_extF80(input_arg1)
  ```

  **C implementation:** [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

  Source: [softfloat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-113) · [LMX adapter: number.lm2:15391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15391) · [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e8bdc436e2c60340).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15175)

  **Call shape [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15175):**

  ```lm2
  number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44) · [ui64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-53)

  Source: [softfloat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-116) · [LMX adapter: number.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15169) · [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2f3df2b04b59a405).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15405)

  **Call shape [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15405):**

  ```lm2
  number\float\softfloat\ui64_to_f128(input_arg1)
  ```

  **C implementation:** [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

  Source: [softfloat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-114) · [LMX adapter: number.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15400) · [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e31075d1ac295b39).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15186)

  **Call shape [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15186):**

  ```lm2
  number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44) · [ui64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-53)

  Source: [softfloat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-117) · [LMX adapter: number.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15180) · [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b5e816686d88197b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15414)

  **Call shape [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15414):**

  ```lm2
  number\float\softfloat\ui64_to_f16(input_arg1)
  ```

  **C implementation:** [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

  Source: [softfloat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-109) · [LMX adapter: number.lm2:15409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15409) · [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2eae39082113d72b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15423)

  **Call shape [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15423):**

  ```lm2
  number\float\softfloat\ui64_to_f32(input_arg1)
  ```

  **C implementation:** [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

  Source: [softfloat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-110) · [LMX adapter: number.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15418) · [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_06912acde5b8bfcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15432)

  **Call shape [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15432):**

  ```lm2
  number\float\softfloat\ui64_to_f64(input_arg1)
  ```

  **C implementation:** [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

  Source: [softfloat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-111) · [LMX adapter: number.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15427) · [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3257adc27c9c1541).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-f80-2"></a>
### Extended 80-bit format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L15197)

  **Call shape [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L15197):**

  ```lm2
  number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46) · [extF80M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-55)

  Source: [softfloat.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-300) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9c10f0333a91d9a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15203)

  **Call shape [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15203):**

  ```lm2
  number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45) · [extF80M_eq_signaling.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-54)

  Source: [softfloat.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-303) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e22a675c48404dea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15263)

  **Call shape [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15263):**

  ```lm2
  number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  **C implementation:** [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

  Source: [softfloat.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-306) · [LMX adapter: number.lm2:15258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15258) · [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f0887eb8142be3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L15209)

  **Call shape [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L15209):**

  ```lm2
  number\float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45) · [extF80M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-54)

  Source: [softfloat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-301) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4cb8d3c3b0a5f3cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15215)

  **Call shape [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15215):**

  ```lm2
  number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46) · [extF80M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-55)

  Source: [softfloat.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-304) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ca16ee433bf305b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L15221)

  **Call shape [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L15221):**

  ```lm2
  number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45) · [extF80M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-54)

  Source: [softfloat.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-302) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a69c627293310b0b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15227)

  **Call shape [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15227):**

  ```lm2
  number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46) · [extF80M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-55)

  Source: [softfloat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-305) · [LMX adapter: number.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e24a37a703d0176).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13339)

  **Call shape [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13339):**

  ```lm2
  number\float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

  Source: [softfloat.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-271) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4927f978f652b68d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13345)

  **Call shape [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13345):**

  ```lm2
  number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-274) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f2c93a4c8c3dc3b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13414)

  **Call shape [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13414):**

  ```lm2
  number\float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_e7f3d13c0dab62a7"></a>
  **LMX example · `extF80_isSignalingNaN`**

  Record the answer from `extF80_isSignalingNaN` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-277) · [LMX adapter: number.lm2:13409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13409) · [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e7f3d13c0dab62a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13351)

  **Call shape [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13351):**

  ```lm2
  number\float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

  Source: [softfloat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-272) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2fb942029a90981d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13357)

  **Call shape [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13357):**

  ```lm2
  number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-275) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bf2f94eeb71d1c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13363)

  **Call shape [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13363):**

  ```lm2
  number\float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

  Source: [softfloat.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-273) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d67e2002221dfbe5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13369)

  **Call shape [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13369):**

  ```lm2
  number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-276) · [LMX adapter: number.lm2:13333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_938ef553ab52c13d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-2"></a>
### binary128 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L15274)

  **Call shape [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L15274):**

  ```lm2
  number\float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46) · [f128M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-55)

  Source: [softfloat.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-363) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_367e49654803618c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15280)

  **Call shape [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15280):**

  ```lm2
  number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46) · [f128M_eq_signaling.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-55)

  Source: [softfloat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-366) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9ffe5a187fec92f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15340)

  **Call shape [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15340):**

  ```lm2
  number\float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  **C implementation:** [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

  Source: [softfloat.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-369) · [LMX adapter: number.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15335) · [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5e30659d2e11738f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L15286)

  **Call shape [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L15286):**

  ```lm2
  number\float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45) · [f128M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-54)

  Source: [softfloat.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-364) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_16e05efc015b3bbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15292)

  **Call shape [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15292):**

  ```lm2
  number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46) · [f128M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-55)

  Source: [softfloat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-367) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_78b28f0b8494876f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L15298)

  **Call shape [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L15298):**

  ```lm2
  number\float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45) · [f128M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-54)

  Source: [softfloat.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-365) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75a53630764a7267).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15304)

  **Call shape [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15304):**

  ```lm2
  number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46) · [f128M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-55)

  Source: [softfloat.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-368) · [LMX adapter: number.lm2:15268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1165404494c28f93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13491)

  **Call shape [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13491):**

  ```lm2
  number\float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

  Source: [softfloat.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-332) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_21bab0c7a628db79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13497)

  **Call shape [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13497):**

  ```lm2
  number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-335) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a4eae39389ab0bdc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13566)

  **Call shape [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13566):**

  ```lm2
  number\float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_28cd63699e3b2710"></a>
  **LMX example · `f128_isSignalingNaN`**

  Record the answer from `f128_isSignalingNaN` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f128_isSignalingNaN(inputFloat128T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-338) · [LMX adapter: number.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13561) · [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28cd63699e3b2710).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L13503)

  **Call shape [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L13503):**

  ```lm2
  number\float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

  Source: [softfloat.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-333) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e03647c6046b8b6b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13509)

  **Call shape [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13509):**

  ```lm2
  number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-336) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c034cf49c61de0ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13515)

  **Call shape [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13515):**

  ```lm2
  number\float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

  Source: [softfloat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-334) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4a88891c2ff3da4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13521)

  **Call shape [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13521):**

  ```lm2
  number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-337) · [LMX adapter: number.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f57d8d5e6c976a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-2"></a>
### 16-bit representations

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13643)

  **Call shape [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13643):**

  ```lm2
  number\float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

  Source: [softfloat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-164) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e5ece3dd9a6085b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13649)

  **Call shape [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13649):**

  ```lm2
  number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-167) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2cedf6ac2fef4200).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13718)

  **Call shape [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13718):**

  ```lm2
  number\float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_eeb4e8e65c25d83e"></a>
  **LMX example · `f16_isSignalingNaN`**

  Record the answer from `f16_isSignalingNaN` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f16_isSignalingNaN(inputFloat16T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-170) · [LMX adapter: number.lm2:13713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13713) · [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeb4e8e65c25d83e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L13655)

  **Call shape [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L13655):**

  ```lm2
  number\float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

  Source: [softfloat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-165) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f4e66b4d14c5ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13661)

  **Call shape [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13661):**

  ```lm2
  number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-168) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c38367ae37aafbb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13667)

  **Call shape [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13667):**

  ```lm2
  number\float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

  Source: [softfloat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-166) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b33be2445b6e9bdc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13673)

  **Call shape [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13673):**

  ```lm2
  number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-169) · [LMX adapter: number.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9a47e8520825d2af).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-2"></a>
### binary32 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13795)

  **Call shape [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13795):**

  ```lm2
  number\float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

  Source: [softfloat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-199) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fd52152f1afd7d6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13801)

  **Call shape [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13801):**

  ```lm2
  number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-202) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de97c8e36c23621).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13870)

  **Call shape [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13870):**

  ```lm2
  number\float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_85f75ff6579b686d"></a>
  **LMX example · `f32_isSignalingNaN`**

  Record the answer from `f32_isSignalingNaN` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f32_isSignalingNaN(inputFloat32T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-205) · [LMX adapter: number.lm2:13865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13865) · [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_85f75ff6579b686d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L13807)

  **Call shape [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L13807):**

  ```lm2
  number\float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

  Source: [softfloat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-200) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7f0c90ad9c95c5e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13813)

  **Call shape [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13813):**

  ```lm2
  number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-203) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b381e09c412785d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13819)

  **Call shape [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13819):**

  ```lm2
  number\float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

  Source: [softfloat.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-201) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_514e1c00bc14146b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13825)

  **Call shape [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13825):**

  ```lm2
  number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-204) · [LMX adapter: number.lm2:13789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_afcb79a64d31dccf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### LMX example · `f32_eq`

Two `float32_t` values hold zero as `0x00000000` and `0x80000000`. Compare their numeric values under IEEE 754.

```lm2
SignedZeros:
    number\float\softfloat\float32_t: positive
    number\float\softfloat\float32_t: negative
    return: native_bool
    run:
        return: number\float\softfloat\f32_eq(positive negative)
```

The result is true. Their sign bits differ but both values are zero.

[`f32_eq`](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fd52152f1afd7d6e) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L71)

**Practical examples**

- [Exact addition and IEEE 754 rounding flags](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#scenario-more_science_ieee_addition_flags)

<a id="family-f64-2"></a>
### binary64 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13947)

  **Call shape [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13947):**

  ```lm2
  number\float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

  Source: [softfloat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-234) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_313bcb4f4ad97903).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13953)

  **Call shape [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13953):**

  ```lm2
  number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

  Source: [softfloat.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-237) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74b0c44f609a993c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14022)

  **Call shape [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14022):**

  ```lm2
  number\float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_4e35b65da2f7a2ec"></a>
  **LMX example · `f64_isSignalingNaN`**

  Record the answer from `f64_isSignalingNaN` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f64_isSignalingNaN(inputFloat64T1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

  Source: [softfloat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-240) · [LMX adapter: number.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14017) · [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4e35b65da2f7a2ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L13959)

  **Call shape [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L13959):**

  ```lm2
  number\float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

  Source: [softfloat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-235) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f724c59f96d68642).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13965)

  **Call shape [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13965):**

  ```lm2
  number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

  Source: [softfloat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-238) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7989ee3a62904c78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13971)

  **Call shape [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13971):**

  ```lm2
  number\float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

  Source: [softfloat.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-236) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3fa1483a4dbf58de).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13977)

  **Call shape [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13977):**

  ```lm2
  number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

  Source: [softfloat.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-239) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8e42d57607521465).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-arithmetic"></a>
## Arithmetic

SoftFloat rounding mode and exception flags belong to its software arithmetic. After a calculation, flags indicate conditions such as an inexact result, overflow or division by zero.


<a id="family-f80-3"></a>
### Extended 80-bit format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14836)

  **Call shape [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14836):**

  ```lm2
  number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45) · [extF80M_add.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-86)

  Source: [softfloat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-294) · [LMX adapter: number.lm2:14829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_94277bf8aba65950).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14843)

  **Call shape [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14843):**

  ```lm2
  number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47) · [extF80M_div.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-58)

  Source: [softfloat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-297) · [LMX adapter: number.lm2:14829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_db92bdb30b64849a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14850)

  **Call shape [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14850):**

  ```lm2
  number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47) · [extF80M_mul.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-58)

  Source: [softfloat.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-296) · [LMX adapter: number.lm2:14829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56152a505740c0f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14857)

  **Call shape [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14857):**

  ```lm2
  number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47) · [extF80M_rem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-58)

  Source: [softfloat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-298) · [LMX adapter: number.lm2:14829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60d73e88105d0653).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14864)

  **Call shape [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14864):**

  ```lm2
  number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45) · [extF80M_sub.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-86)

  Source: [softfloat.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-295) · [LMX adapter: number.lm2:14829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4e8658ddc100e61).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13305)

  **Call shape [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13305):**

  ```lm2
  number\float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2c57de8a60a96b38"></a>
  **LMX example · `extF80_add`**

  Collect the inputs of `extF80_add` in one method description.

  ```lm2
  ReadExtF80Add:
      number\float\softfloat\extFloat80_t: inputExtFloat80T1
      number\float\softfloat\extFloat80_t: inputExtFloat80T2
      return: number\float\softfloat\extFloat80_t
      run:
          return: number\float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
  ```

  Calling `run` yields a `extFloat80_t` value that another method of the same input type can receive.

  **C implementation:** [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

  Source: [softfloat.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-265) · [LMX adapter: number.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2c57de8a60a96b38).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13311)

  **Call shape [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13311):**

  ```lm2
  number\float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

  Source: [softfloat.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-268) · [LMX adapter: number.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_02c7fee9df80acbe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13317)

  **Call shape [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13317):**

  ```lm2
  number\float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

  Source: [softfloat.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-267) · [LMX adapter: number.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bbdda61bdb64d6aa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13323)

  **Call shape [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13323):**

  ```lm2
  number\float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

  Source: [softfloat.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-269) · [LMX adapter: number.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_32b5b9b54c923e1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13329)

  **Call shape [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13329):**

  ```lm2
  number\float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

  Source: [softfloat.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-266) · [LMX adapter: number.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e45a72ced8c7af0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-3"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3`, `arg4` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L15024)

  **Call shape [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L15024):**

  ```lm2
  number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46) · [f128M_add.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-84)

  Source: [softfloat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-353) · [LMX adapter: number.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4a5d22ceae5fac7e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L15031)

  **Call shape [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L15031):**

  ```lm2
  number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47) · [f128M_div.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-57)

  Source: [softfloat.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-360) · [LMX adapter: number.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_27187426189e1c3d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L15038)

  **Call shape [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L15038):**

  ```lm2
  number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47) · [f128M_mul.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-57)

  Source: [softfloat.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-355) · [LMX adapter: number.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_388180e5480360b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L15012)

  **Call shape [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L15012):**

  ```lm2
  number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45) · [f128M_mulAdd.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-73)

  Source: [softfloat.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-357) · [LMX adapter: number.lm2:15004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15004) · [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_64d66187fe2ef2b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L15045)

  **Call shape [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L15045):**

  ```lm2
  number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47) · [f128M_rem.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-57)

  Source: [softfloat.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-361) · [LMX adapter: number.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cd5109b49ce58b90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L15052)

  **Call shape [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L15052):**

  ```lm2
  number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46) · [f128M_sub.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-84)

  Source: [softfloat.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-354) · [LMX adapter: number.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2e028c130dffa245).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L13446)

  **Call shape [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L13446):**

  ```lm2
  number\float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_e70e656bfc1fd2cc"></a>
  **LMX example · `f128_add`**

  Collect the inputs of `f128_add` in one method description.

  ```lm2
  ReadF128Add:
      number\float\softfloat\float128_t: inputFloat128T1
      number\float\softfloat\float128_t: inputFloat128T2
      return: number\float\softfloat\float128_t
      run:
          return: number\float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
  ```

  Calling `run` yields a `float128_t` value that another method of the same input type can receive.

  **C implementation:** [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

  Source: [softfloat.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-325) · [LMX adapter: number.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e70e656bfc1fd2cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L13452)

  **Call shape [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L13452):**

  ```lm2
  number\float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

  Source: [softfloat.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-329) · [LMX adapter: number.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1157ef3729ce03f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13458)

  **Call shape [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13458):**

  ```lm2
  number\float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

  Source: [softfloat.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-327) · [LMX adapter: number.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bf405d39bea7a8d2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13481)

  **Call shape [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13481):**

  ```lm2
  number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-328) · [LMX adapter: number.lm2:13474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13474) · [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_73c59907436a802e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13464)

  **Call shape [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13464):**

  ```lm2
  number\float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

  Source: [softfloat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-330) · [LMX adapter: number.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38b5224be755b261).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13470)

  **Call shape [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13470):**

  ```lm2
  number\float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

  Source: [softfloat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-326) · [LMX adapter: number.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_49b20d79936d47eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-3"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L13598)

  **Call shape [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L13598):**

  ```lm2
  number\float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5480714c999883ca"></a>
  **LMX example · `f16_add`**

  Collect the inputs of `f16_add` in one method description.

  ```lm2
  ReadF16Add:
      number\float\softfloat\float16_t: inputFloat16T1
      number\float\softfloat\float16_t: inputFloat16T2
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

  Source: [softfloat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-157) · [LMX adapter: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5480714c999883ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L13604)

  **Call shape [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L13604):**

  ```lm2
  number\float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

  Source: [softfloat.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-161) · [LMX adapter: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5d3c905956ae4dcc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13610)

  **Call shape [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13610):**

  ```lm2
  number\float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

  Source: [softfloat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-159) · [LMX adapter: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_840d3e110aae4c0b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13633)

  **Call shape [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13633):**

  ```lm2
  number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-160) · [LMX adapter: number.lm2:13626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13626) · [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_644e0c15c30540a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13616)

  **Call shape [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13616):**

  ```lm2
  number\float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

  Source: [softfloat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-162) · [LMX adapter: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_432477f7a1b7ed24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13622)

  **Call shape [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13622):**

  ```lm2
  number\float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

  Source: [softfloat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-158) · [LMX adapter: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eedc30f6086699d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-3"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L13750)

  **Call shape [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L13750):**

  ```lm2
  number\float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_1c243ee297004c7e"></a>
  **LMX example · `f32_add`**

  Collect the inputs of `f32_add` in one method description.

  ```lm2
  ReadF32Add:
      number\float\softfloat\float32_t: inputFloat32T1
      number\float\softfloat\float32_t: inputFloat32T2
      return: number\float\softfloat\float32_t
      run:
          return: number\float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
  ```

  Calling `run` yields a `float32_t` value that another method of the same input type can receive.

  **C implementation:** [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

  Source: [softfloat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-192) · [LMX adapter: number.lm2:13744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1c243ee297004c7e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L13756)

  **Call shape [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L13756):**

  ```lm2
  number\float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

  Source: [softfloat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-196) · [LMX adapter: number.lm2:13744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_906bc918952e7d7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13762)

  **Call shape [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13762):**

  ```lm2
  number\float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

  Source: [softfloat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-194) · [LMX adapter: number.lm2:13744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6610eaaa4e6c7374).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13785)

  **Call shape [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13785):**

  ```lm2
  number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-195) · [LMX adapter: number.lm2:13778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13778) · [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_134c0c119f596a27).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13768)

  **Call shape [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13768):**

  ```lm2
  number\float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

  Source: [softfloat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-197) · [LMX adapter: number.lm2:13744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38a8e6fe8acdfb48).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13774)

  **Call shape [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13774):**

  ```lm2
  number\float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

  Source: [softfloat.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-193) · [LMX adapter: number.lm2:13744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_59569f001979613b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64-3"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L13902)

  **Call shape [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L13902):**

  ```lm2
  number\float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_6be15be8fda95332"></a>
  **LMX example · `f64_add`**

  Collect the inputs of `f64_add` in one method description.

  ```lm2
  ReadF64Add:
      number\float\softfloat\float64_t: inputFloat64T1
      number\float\softfloat\float64_t: inputFloat64T2
      return: number\float\softfloat\float64_t
      run:
          return: number\float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
  ```

  Calling `run` yields a `float64_t` value that another method of the same input type can receive.

  **C implementation:** [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

  Source: [softfloat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-227) · [LMX adapter: number.lm2:13896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6be15be8fda95332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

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
              old_mode := SoftFloatNative\roundingMode()
              old_flags := SoftFloatNative\exceptionFlags()
          SoftFloatNative\setRoundingMode(SoftFloatNative\roundToNearestEven())
          SoftFloatNative\setExceptionFlags(0)
          number\float\softfloat\float64_t: a b
          a\v := 0x3ff8000000000000
          b\v := 0x4002000000000000
          number\float\softfloat\float64_t: sum := number\float\f64_add(a b)
          Standard\assert(sum\v = 0x400e000000000000 && SoftFloatNative\exceptionFlags() = 0)
          a\v := 0x3ff0000000000000
          b\v := 0x3ca0000000000000
          sum := number\float\f64_add(a b)
          Standard\assert(sum\v = a\v && SoftFloatNative\exceptionFlags() = SoftFloatNative\inexactFlag())
          SoftFloatNative\setRoundingMode(old_mode)
          SoftFloatNative\setExceptionFlags(old_flags)
          Standard\puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
          return: 0
  ```

  The first sum is 3.75 with no exceptions. The second rounds to 1 and sets Inexact; restore the previous rounding mode and flags afterward.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=en&ref=main#line-1)

- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L13908)

  **Call shape [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L13908):**

  ```lm2
  number\float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

  Source: [softfloat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-231) · [LMX adapter: number.lm2:13896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d4957181f28596f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13914)

  **Call shape [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13914):**

  ```lm2
  number\float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

  Source: [softfloat.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-229) · [LMX adapter: number.lm2:13896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9420b1b8c354b179).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13937)

  **Call shape [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13937):**

  ```lm2
  number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

  Source: [softfloat.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-230) · [LMX adapter: number.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13930) · [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d1e7aa96cf23a65d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13920)

  **Call shape [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13920):**

  ```lm2
  number\float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

  Source: [softfloat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-232) · [LMX adapter: number.lm2:13896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8aa8e33ed3f113fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13926)

  **Call shape [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13926):**

  ```lm2
  number\float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  **C implementation:** [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

  Source: [softfloat.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-228) · [LMX adapter: number.lm2:13896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1b5a96a2a6076c40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Number whose square root is computed. |
| `arg2` | Output representation in `extF80M_sqrt` and `f128M_sqrt`; other forms return the value directly. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14875)

  **Call shape [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14875):**

  ```lm2
  number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46) · [extF80M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-55)

  Source: [softfloat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-299) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6e187ecc809b35af).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13295)

  **Call shape [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13295):**

  ```lm2
  number\float\softfloat\extF80_sqrt(input_arg1)
  ```

  **C implementation:** [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-270) · [LMX adapter: number.lm2:13290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13290) · [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60b84e9cfac9b587).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L15074)

  **Call shape [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L15074):**

  ```lm2
  number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46) · [f128M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-55)

  Source: [softfloat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-362) · [LMX adapter: number.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15068) · [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c9458016fc81db43).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13436)

  **Call shape [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13436):**

  ```lm2
  number\float\softfloat\f128_sqrt(input_arg1)
  ```

  **C implementation:** [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-331) · [LMX adapter: number.lm2:13431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13431) · [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ff6f7af24468277).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13588)

  **Call shape [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13588):**

  ```lm2
  number\float\softfloat\f16_sqrt(input_arg1)
  ```

  <a id="worked-capi_6c9d879d129b7849"></a>
  **LMX example · `f16_sqrt`**

  Collect the inputs of `f16_sqrt` in one method description.

  ```lm2
  ReadF16Sqrt:
      number\float\softfloat\float16_t: inputFloat16T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f16_sqrt(inputFloat16T1)
  ```

  Calling `run` yields a `float16_t` value that another method of the same input type can receive.

  **C implementation:** [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

  Source: [softfloat.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-163) · [LMX adapter: number.lm2:13583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13583) · [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c9d879d129b7849).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13740)

  **Call shape [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13740):**

  ```lm2
  number\float\softfloat\f32_sqrt(input_arg1)
  ```

  **C implementation:** [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-198) · [LMX adapter: number.lm2:13735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13735) · [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_da15f789be9e1d22).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13892)

  **Call shape [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13892):**

  ```lm2
  number\float\softfloat\f64_sqrt(input_arg1)
  ```

  **C implementation:** [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

  Source: [softfloat.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-233) · [LMX adapter: number.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13887) · [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f43747a304a4ec1f).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `arg1` — IEEE 754 flag bitmask added to the current SoftFloat exception state.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15444)

  ---------------------------------------------------------------------------- | Raises the exceptions specified by `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Call shape [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15444):**

  ```lm2
  number\float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  <a id="worked-capi_6c03e5dc42ae5b4e"></a>
  **LMX example · `softfloat_raiseFlags`**

  Count calls to `softfloat_raiseFlags` while processing the next item.

  ```lm2
  if: hasItem
      number\float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [softfloat_raiseFlags.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-46)

  Source: [softfloat_raiseFlags.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-40) · [softfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15437)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c03e5dc42ae5b4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

[All operator groups](../operators.en.md)
