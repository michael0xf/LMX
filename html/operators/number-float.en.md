# Floating-point numbers

Floating-point numbers — the Berkeley SoftFloat and FP16 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\float`.

These operations use explicit binary formats: binary16, binary32, binary64, extended 80-bit and binary128. An argument holds the encoding of a number in its format. The `fp16_ieee` conversions use IEEE binary16, while `fp16_alt` uses ARM's alternative 16-bit format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FP16 | [Help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L11567) | IEEE and ARM alternative half-precision conversions. |
| Berkeley SoftFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L11668) | Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases. |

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

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13405)

  **Call shape [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13405):**

  ```lm2
  number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1002d6d4221d7474).

- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13566)

  **Call shape [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13566):**

  ```lm2
  number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0f856cf795768cc3).

- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12525)

  **Call shape [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12525):**

  ```lm2
  number\float\softfloat\extF80M_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fddd1b965fde99e8).

- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12534)

  **Call shape [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12534):**

  ```lm2
  number\float\softfloat\extF80M_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f73e8cd9ef67150f).

- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12543)

  **Call shape [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12543):**

  ```lm2
  number\float\softfloat\extF80M_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3a52bcc6461a1d6).

- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13464)

  **Call shape [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13464):**

  ```lm2
  number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f2b0b61dd1bb3d5).

- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13417)

  **Call shape [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13417):**

  ```lm2
  number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_479160f805fe7565).

- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13477)

  **Call shape [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13477):**

  ```lm2
  number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3494e5a8f4002ac5).

- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13428)

  **Call shape [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13428):**

  ```lm2
  number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fbbe1d1c470c333).

- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13490)

  **Call shape [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13490):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dc14c34e1eedc9d0).

- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13439)

  **Call shape [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13439):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f3bdf9cfce9935cb).

- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13503)

  **Call shape [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13503):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f610bb96bf8609d0).

- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13450)

  **Call shape [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13450):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_951a27482d72f6be).

- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12784)

  **Call shape [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12784):**

  ```lm2
  number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9b12329295901522).

- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L11770)

  **Call shape [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L11770):**

  ```lm2
  number\float\softfloat\extF80_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e3c8db0562c27d1).

- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11779)

  **Call shape [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11779):**

  ```lm2
  number\float\softfloat\extF80_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee6225fb6690d562).

- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11788)

  **Call shape [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11788):**

  ```lm2
  number\float\softfloat\extF80_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74c51d8a56a4db89).

- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11797)

  **Call shape [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11797):**

  ```lm2
  number\float\softfloat\extF80_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b34b4a89521e94b1).

- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12797)

  **Call shape [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12797):**

  ```lm2
  number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7e49cbd5044ea73e).

- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12737)

  **Call shape [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12737):**

  ```lm2
  number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9f9363ccebc9918d).

- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12810)

  **Call shape [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12810):**

  ```lm2
  number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4af99881e5570623).

- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12748)

  **Call shape [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12748):**

  ```lm2
  number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_55a2c4313a72ae71).

- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12823)

  **Call shape [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12823):**

  ```lm2
  number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7be9f46360556049).

- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12759)

  **Call shape [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12759):**

  ```lm2
  number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9dcfba27417bd69a).

- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12836)

  **Call shape [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12836):**

  ```lm2
  number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5c42ca9c97b4b34e).

- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12770)

  **Call shape [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12770):**

  ```lm2
  number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_444b15c67f4f881e).

<a id="family-f128"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13596)

  **Call shape [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13596):**

  ```lm2
  number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cf3c9892d0592494).

- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13746)

  **Call shape [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13746):**

  ```lm2
  number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e4dce6287b99599c).

- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12603)

  **Call shape [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12603):**

  ```lm2
  number\float\softfloat\f128M_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fe112ec86e2f1854).

- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12612)

  **Call shape [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12612):**

  ```lm2
  number\float\softfloat\f128M_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb14305637199b).

- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12621)

  **Call shape [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12621):**

  ```lm2
  number\float\softfloat\f128M_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_615a7a184f1fcd3c).

- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13696)

  **Call shape [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13696):**

  ```lm2
  number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b40a4221f0c1f748).

- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13608)

  **Call shape [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13608):**

  ```lm2
  number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56869a0fb2313354).

- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13709)

  **Call shape [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13709):**

  ```lm2
  number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea172e43efc039f4).

- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13619)

  **Call shape [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13619):**

  ```lm2
  number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeadbaa9f5e38b21).

- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13722)

  **Call shape [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13722):**

  ```lm2
  number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_114faffd429aa6bd).

- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13630)

  **Call shape [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13630):**

  ```lm2
  number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de0a220ec2b84f8).

- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13735)

  **Call shape [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13735):**

  ```lm2
  number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9db65facb3c89e48).

- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13641)

  **Call shape [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13641):**

  ```lm2
  number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9fda389957813416).

- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12895)

  **Call shape [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12895):**

  ```lm2
  number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c4b78dec8c708a76).

- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L11914)

  **Call shape [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L11914):**

  ```lm2
  number\float\softfloat\f128_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75099c018224a30c).

- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11923)

  **Call shape [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11923):**

  ```lm2
  number\float\softfloat\f128_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1cba2a4a0bb6c817).

- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11932)

  **Call shape [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11932):**

  ```lm2
  number\float\softfloat\f128_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_538a348f4e11022f).

- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11941)

  **Call shape [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11941):**

  ```lm2
  number\float\softfloat\f128_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bca971257a2f4c7).

- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12908)

  **Call shape [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12908):**

  ```lm2
  number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c26d786613038bba).

- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12848)

  **Call shape [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12848):**

  ```lm2
  number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_82c6dfae1e837a3b).

- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12921)

  **Call shape [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12921):**

  ```lm2
  number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c51bbf6ac76cfb0d).

- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12859)

  **Call shape [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12859):**

  ```lm2
  number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_03015f5808cacba7).

- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12934)

  **Call shape [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12934):**

  ```lm2
  number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_be678feda884549a).

- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12870)

  **Call shape [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12870):**

  ```lm2
  number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ff7fd6ecdfdfdff5).

- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12947)

  **Call shape [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12947):**

  ```lm2
  number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeeabac9cea86602).

- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12881)

  **Call shape [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12881):**

  ```lm2
  number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_166b74eb3ea18aa4).

<a id="family-f16"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |
| `h`, `f`, `encoded`, `value` | fp16 input is a 16-bit encoding or float32 value. The `ieee` and `alt` families use their respective 16-bit formats. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13006)

  **Call shape [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13006):**

  ```lm2
  number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_febe3b1bfaf41f4f).

- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12058)

  **Call shape [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12058):**

  ```lm2
  number\float\softfloat\f16_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_dfc4ff11c45061d1).

- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13069)

  **Call shape [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13069):**

  ```lm2
  number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6f7e94b216025de0).

- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12067)

  **Call shape [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12067):**

  ```lm2
  number\float\softfloat\f16_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3aed9e2361e75396).

- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13080)

  **Call shape [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13080):**

  ```lm2
  number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_addf765250d37a86).

- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12076)

  **Call shape [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12076):**

  ```lm2
  number\float\softfloat\f16_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_37a8588cd062157d).

- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12085)

  **Call shape [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12085):**

  ```lm2
  number\float\softfloat\f16_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5cf6d280930e7ffd).

- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13019)

  **Call shape [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13019):**

  ```lm2
  number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e47e41f55af57379).

- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12959)

  **Call shape [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12959):**

  ```lm2
  number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aafbfef62f72b831).

- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13032)

  **Call shape [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13032):**

  ```lm2
  number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_652e1bb744d6692f).

- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12970)

  **Call shape [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12970):**

  ```lm2
  number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eec5038a3ae861d2).

- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13045)

  **Call shape [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13045):**

  ```lm2
  number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a798365d89d4c60).

- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12981)

  **Call shape [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12981):**

  ```lm2
  number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_18fc02fb3415981c).

- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13058)

  **Call shape [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13058):**

  ```lm2
  number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_056677fc1f126126).

- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12992)

  **Call shape [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12992):**

  ```lm2
  number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a84325ff4a13c28).

- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11629)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

  **Call shape [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11629):**

  ```lm2
  number\float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_787b339a01eaeb12).

- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11592)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11592):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e9c66d559c0d3541).

- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11610)

  Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11610):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_d4fe9dfd00889900).

- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11636)

  Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

  **Call shape [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11636):**

  ```lm2
  number\float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e913ebfed223b8ee).

- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11599)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

  **Call shape [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11599):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_28c5f578890d1dbf).

- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11617)

  Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

  **Call shape [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11617):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_489e42148ed8b5b6).

- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L11645)

  **Call shape [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L11645):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_116ba00baa7b24a7).

- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L11575)

  **Call shape [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L11575):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_21e753e6992e30af).

- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L11650)

  **Call shape [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L11650):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_13a34a69631f0371).

- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L11581)

  Explicit scalar C entries for header-only FP16; no native half ABI needed.

  **Call shape [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L11581):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_fp16.md#method-capi_e39a35e284e54833).

<a id="example-capi_e39a35e284e54833"></a>
#### Call template: `number\float\lmx_fp16_ieee_to_float`

Decode IEEE binary16 bit pattern 0x3e00 to the exactly representable float 1.5.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.uint16_t: encoded
        return: float
        run:
            return: number\float\lmx_fp16_ieee_to_float(encoded)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `encoded` | `15872` — The uint16_t IEEE binary16 encoding 0x3e00. |

The check expects the native result: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="family-f32"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13139)

  **Call shape [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13139):**

  ```lm2
  number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4994121b4e3246b2).

- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12202)

  **Call shape [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12202):**

  ```lm2
  number\float\softfloat\f32_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_849c49e7bb0fc719).

- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13202)

  **Call shape [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13202):**

  ```lm2
  number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_66e23123cc04b97a).

- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12211)

  **Call shape [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12211):**

  ```lm2
  number\float\softfloat\f32_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3e1627ba868a04fc).

- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13213)

  **Call shape [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13213):**

  ```lm2
  number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_89df8c77abc0ff83).

- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12220)

  **Call shape [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12220):**

  ```lm2
  number\float\softfloat\f32_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28aad585384401b0).

- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12229)

  **Call shape [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12229):**

  ```lm2
  number\float\softfloat\f32_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7db3420859b1d046).

- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13152)

  **Call shape [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13152):**

  ```lm2
  number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0b828faba2b87286).

- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13092)

  **Call shape [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13092):**

  ```lm2
  number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_63eb69b936060ee4).

- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13165)

  **Call shape [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13165):**

  ```lm2
  number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ddb89d6aa8b44a28).

- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13103)

  **Call shape [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13103):**

  ```lm2
  number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3f52f440eb3a21f2).

- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13178)

  **Call shape [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13178):**

  ```lm2
  number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2028477b5d6154df).

- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13114)

  **Call shape [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13114):**

  ```lm2
  number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_98a289244468c645).

- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13191)

  **Call shape [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13191):**

  ```lm2
  number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d8aa5f118dccb1ad).

- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13125)

  **Call shape [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13125):**

  ```lm2
  number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_236609e67e664ff8).

<a id="family-f64"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13272)

  **Call shape [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13272):**

  ```lm2
  number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4819eb8bf0337227).

- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12346)

  **Call shape [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12346):**

  ```lm2
  number\float\softfloat\f64_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38eafd6b6a8d08af).

- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13335)

  **Call shape [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13335):**

  ```lm2
  number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_aca2746ce08ddcac).

- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12355)

  **Call shape [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12355):**

  ```lm2
  number\float\softfloat\f64_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ea491535809c2176).

- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13346)

  **Call shape [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13346):**

  ```lm2
  number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3350cba54d40e24a).

- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12364)

  **Call shape [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12364):**

  ```lm2
  number\float\softfloat\f64_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_daba76c8b437021a).

- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12373)

  **Call shape [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12373):**

  ```lm2
  number\float\softfloat\f64_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2469eaac1af29340).

- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13285)

  **Call shape [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13285):**

  ```lm2
  number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b39fc24050b99e8f).

- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13225)

  **Call shape [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13225):**

  ```lm2
  number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4c7ece6c702a4992).

- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13298)

  **Call shape [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13298):**

  ```lm2
  number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_54311251a136ed87).

- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13236)

  **Call shape [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13236):**

  ```lm2
  number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0970eaa65dfa1645).

- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13311)

  **Call shape [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13311):**

  ```lm2
  number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_47df121659794e20).

- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13247)

  **Call shape [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13247):**

  ```lm2
  number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bb35110b97238306).

- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13324)

  **Call shape [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13324):**

  ```lm2
  number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3dff10b9188e7a36).

- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13258)

  **Call shape [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13258):**

  ```lm2
  number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7a3ff5f38ab3dadf).

<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input integer of the indicated signedness and width. |
| `arg2` | In `to_extF80M`/`to_f128M`, output representation storage; other forms return the number by value. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12383)

  **Call shape [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12383):**

  ```lm2
  number\float\softfloat\i32_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_10b19992bd17699f).

- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13357)

  **Call shape [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13357):**

  ```lm2
  number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fcb4719d2ce6005d).

- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12392)

  **Call shape [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12392):**

  ```lm2
  number\float\softfloat\i32_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5af0a93eec380674).

- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13368)

  **Call shape [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13368):**

  ```lm2
  number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_df25cf787b40def7).

- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12401)

  **Call shape [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12401):**

  ```lm2
  number\float\softfloat\i32_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_22bda176c9691dbc).

- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12410)

  **Call shape [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12410):**

  ```lm2
  number\float\softfloat\i32_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ed3a4857704fb89).

- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12419)

  **Call shape [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12419):**

  ```lm2
  number\float\softfloat\i32_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a08f820bca338b0).

- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12429)

  **Call shape [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12429):**

  ```lm2
  number\float\softfloat\i64_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f78e2183c87fc9ea).

- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13379)

  **Call shape [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13379):**

  ```lm2
  number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5863428645b2266f).

- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12438)

  **Call shape [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12438):**

  ```lm2
  number\float\softfloat\i64_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7c4d4013721787be).

- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13390)

  **Call shape [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13390):**

  ```lm2
  number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_42151f4d9d1e3575).

- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12447)

  **Call shape [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12447):**

  ```lm2
  number\float\softfloat\i64_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_032dcfbe10dfe46c).

- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12456)

  **Call shape [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12456):**

  ```lm2
  number\float\softfloat\i64_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_081060c4cf847de7).

- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12465)

  **Call shape [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12465):**

  ```lm2
  number\float\softfloat\i64_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1a54e23e7563eaa6).

- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12631)

  **Call shape [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12631):**

  ```lm2
  number\float\softfloat\ui32_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_722ab3432edc31dc).

- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13768)

  **Call shape [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13768):**

  ```lm2
  number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_282ff5ae017532f1).

- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12640)

  **Call shape [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12640):**

  ```lm2
  number\float\softfloat\ui32_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b2a4324e0d66d0a3).

- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13779)

  **Call shape [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13779):**

  ```lm2
  number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ee11b7af19d433fd).

- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12649)

  **Call shape [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12649):**

  ```lm2
  number\float\softfloat\ui32_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8bfbdb6e8f845964).

- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12658)

  **Call shape [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12658):**

  ```lm2
  number\float\softfloat\ui32_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_99742a7a9cfc8820).

- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Call shape [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number\float\softfloat\ui32_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_52f05f046b9e3296).

- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12677)

  **Call shape [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12677):**

  ```lm2
  number\float\softfloat\ui64_to_extF80(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e8bdc436e2c60340).

- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13790)

  **Call shape [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13790):**

  ```lm2
  number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2f3df2b04b59a405).

- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12686)

  **Call shape [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12686):**

  ```lm2
  number\float\softfloat\ui64_to_f128(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e31075d1ac295b39).

- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13801)

  **Call shape [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13801):**

  ```lm2
  number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b5e816686d88197b).

- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12695)

  **Call shape [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12695):**

  ```lm2
  number\float\softfloat\ui64_to_f16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2eae39082113d72b).

- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12704)

  **Call shape [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12704):**

  ```lm2
  number\float\softfloat\ui64_to_f32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_06912acde5b8bfcf).

- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12713)

  **Call shape [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12713):**

  ```lm2
  number\float\softfloat\ui64_to_f64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3257adc27c9c1541).

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-f80-2"></a>
### Extended 80-bit format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L12477)

  **Call shape [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L12477):**

  ```lm2
  number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9c10f0333a91d9a1).

- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12483)

  **Call shape [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12483):**

  ```lm2
  number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e22a675c48404dea).

- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12516)

  **Call shape [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12516):**

  ```lm2
  number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f0887eb8142be3).

- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L12489)

  **Call shape [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L12489):**

  ```lm2
  number\float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4cb8d3c3b0a5f3cd).

- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12495)

  **Call shape [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12495):**

  ```lm2
  number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_ca16ee433bf305b2).

- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L12501)

  **Call shape [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L12501):**

  ```lm2
  number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a69c627293310b0b).

- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12507)

  **Call shape [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12507):**

  ```lm2
  number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e24a37a703d0176).

- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L11722)

  **Call shape [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L11722):**

  ```lm2
  number\float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4927f978f652b68d).

- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11728)

  **Call shape [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11728):**

  ```lm2
  number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f2c93a4c8c3dc3b9).

- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11761)

  **Call shape [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11761):**

  ```lm2
  number\float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e7f3d13c0dab62a7).

- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L11734)

  **Call shape [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L11734):**

  ```lm2
  number\float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2fb942029a90981d).

- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11740)

  **Call shape [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11740):**

  ```lm2
  number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1bf2f94eeb71d1c3).

- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L11746)

  **Call shape [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L11746):**

  ```lm2
  number\float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d67e2002221dfbe5).

- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11752)

  **Call shape [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11752):**

  ```lm2
  number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_938ef553ab52c13d).

<a id="family-f128-2"></a>
### binary128 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L12555)

  **Call shape [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L12555):**

  ```lm2
  number\float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_367e49654803618c).

- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12561)

  **Call shape [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12561):**

  ```lm2
  number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9ffe5a187fec92f8).

- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12594)

  **Call shape [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12594):**

  ```lm2
  number\float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5e30659d2e11738f).

- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L12567)

  **Call shape [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L12567):**

  ```lm2
  number\float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_16e05efc015b3bbf).

- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12573)

  **Call shape [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12573):**

  ```lm2
  number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_78b28f0b8494876f).

- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L12579)

  **Call shape [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L12579):**

  ```lm2
  number\float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_75a53630764a7267).

- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12585)

  **Call shape [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12585):**

  ```lm2
  number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1165404494c28f93).

- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L11866)

  **Call shape [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L11866):**

  ```lm2
  number\float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_21bab0c7a628db79).

- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11872)

  **Call shape [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11872):**

  ```lm2
  number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_a4eae39389ab0bdc).

- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11905)

  **Call shape [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11905):**

  ```lm2
  number\float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_28cd63699e3b2710).

- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L11878)

  **Call shape [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L11878):**

  ```lm2
  number\float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e03647c6046b8b6b).

- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11884)

  **Call shape [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11884):**

  ```lm2
  number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c034cf49c61de0ba).

- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L11890)

  **Call shape [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L11890):**

  ```lm2
  number\float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4a88891c2ff3da4).

- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11896)

  **Call shape [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11896):**

  ```lm2
  number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1f57d8d5e6c976a2).

<a id="family-f16-2"></a>
### 16-bit representations

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L12010)

  **Call shape [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L12010):**

  ```lm2
  number\float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1e5ece3dd9a6085b).

- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12016)

  **Call shape [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12016):**

  ```lm2
  number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2cedf6ac2fef4200).

- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12049)

  **Call shape [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12049):**

  ```lm2
  number\float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eeb4e8e65c25d83e).

- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L12022)

  **Call shape [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L12022):**

  ```lm2
  number\float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_53f4e66b4d14c5ec).

- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12028)

  **Call shape [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12028):**

  ```lm2
  number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c38367ae37aafbb7).

- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L12034)

  **Call shape [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L12034):**

  ```lm2
  number\float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b33be2445b6e9bdc).

- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12040)

  **Call shape [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12040):**

  ```lm2
  number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9a47e8520825d2af).

<a id="family-f32-2"></a>
### binary32 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L12154)

  **Call shape [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L12154):**

  ```lm2
  number\float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_fd52152f1afd7d6e).

- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12160)

  **Call shape [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12160):**

  ```lm2
  number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_0de97c8e36c23621).

- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12193)

  **Call shape [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12193):**

  ```lm2
  number\float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_85f75ff6579b686d).

- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L12166)

  **Call shape [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L12166):**

  ```lm2
  number\float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7f0c90ad9c95c5e7).

- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12172)

  **Call shape [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12172):**

  ```lm2
  number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_b381e09c412785d5).

- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L12178)

  **Call shape [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L12178):**

  ```lm2
  number\float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_514e1c00bc14146b).

- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12184)

  **Call shape [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12184):**

  ```lm2
  number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_afcb79a64d31dccf).

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Call template: `number\float\f32_eq`

Compare binary32 +0 and -0; IEEE equality treats the two zeros as equal.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.float32_t: arg1
        c.float32_t: arg2
        return: c.bool
        run:
            return: number\float\f32_eq(arg1 arg2)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | An admitted float32_t with member v=0x00000000. |
| `arg2` | An admitted float32_t with member v=0x80000000. |

Conditions of this example:

- Resolve the exact float32_t aggregate layout; do not substitute host float arguments. The Boolean result uses the pinned _Bool ABI.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L64)

Test execution status: `NOT_RUN`.

<a id="family-f64-2"></a>
### binary64 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L12298)

  **Call shape [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L12298):**

  ```lm2
  number\float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_313bcb4f4ad97903).

- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12304)

  **Call shape [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12304):**

  ```lm2
  number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_74b0c44f609a993c).

- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12337)

  **Call shape [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12337):**

  ```lm2
  number\float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4e35b65da2f7a2ec).

- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L12310)

  **Call shape [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L12310):**

  ```lm2
  number\float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f724c59f96d68642).

- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12316)

  **Call shape [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12316):**

  ```lm2
  number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_7989ee3a62904c78).

- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L12322)

  **Call shape [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L12322):**

  ```lm2
  number\float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_3fa1483a4dbf58de).

- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12328)

  **Call shape [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12328):**

  ```lm2
  number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8e42d57607521465).

<a id="purpose-arithmetic"></a>
## Arithmetic

SoftFloat rounding mode and exception flags belong to its software arithmetic. After a calculation, flags indicate conditions such as an inexact result, overflow or division by zero.


<a id="family-f80-3"></a>
### Extended 80-bit format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L13516)

  **Call shape [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L13516):**

  ```lm2
  number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_94277bf8aba65950).

- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L13523)

  **Call shape [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L13523):**

  ```lm2
  number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_db92bdb30b64849a).

- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L13530)

  **Call shape [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L13530):**

  ```lm2
  number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_56152a505740c0f5).

- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L13537)

  **Call shape [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L13537):**

  ```lm2
  number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60d73e88105d0653).

- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L13544)

  **Call shape [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L13544):**

  ```lm2
  number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f4e8658ddc100e61).

- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L11687)

  **Call shape [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L11687):**

  ```lm2
  number\float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2c57de8a60a96b38).

- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L11693)

  **Call shape [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L11693):**

  ```lm2
  number\float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_02c7fee9df80acbe).

- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L11699)

  **Call shape [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L11699):**

  ```lm2
  number\float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bbdda61bdb64d6aa).

- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L11705)

  **Call shape [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L11705):**

  ```lm2
  number\float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_32b5b9b54c923e1c).

- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L11711)

  **Call shape [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L11711):**

  ```lm2
  number\float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e45a72ced8c7af0f).

<a id="family-f128-3"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3`, `arg4` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L13654)

  **Call shape [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L13654):**

  ```lm2
  number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_4a5d22ceae5fac7e).

- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L13661)

  **Call shape [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L13661):**

  ```lm2
  number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_27187426189e1c3d).

- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L13668)

  **Call shape [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L13668):**

  ```lm2
  number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_388180e5480360b7).

- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13581)

  **Call shape [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13581):**

  ```lm2
  number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_64d66187fe2ef2b8).

- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L13675)

  **Call shape [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L13675):**

  ```lm2
  number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_cd5109b49ce58b90).

- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L13682)

  **Call shape [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L13682):**

  ```lm2
  number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_2e028c130dffa245).

- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L11818)

  **Call shape [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L11818):**

  ```lm2
  number\float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_e70e656bfc1fd2cc).

- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L11824)

  **Call shape [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L11824):**

  ```lm2
  number\float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1157ef3729ce03f4).

- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L11830)

  **Call shape [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L11830):**

  ```lm2
  number\float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_bf405d39bea7a8d2).

- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11855)

  **Call shape [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11855):**

  ```lm2
  number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_73c59907436a802e).

- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L11836)

  **Call shape [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L11836):**

  ```lm2
  number\float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38b5224be755b261).

- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L11842)

  **Call shape [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L11842):**

  ```lm2
  number\float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_49b20d79936d47eb).

<a id="family-f16-3"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L11962)

  **Call shape [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L11962):**

  ```lm2
  number\float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5480714c999883ca).

- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L11968)

  **Call shape [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L11968):**

  ```lm2
  number\float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5d3c905956ae4dcc).

- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L11974)

  **Call shape [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L11974):**

  ```lm2
  number\float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_840d3e110aae4c0b).

- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11999)

  **Call shape [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11999):**

  ```lm2
  number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_644e0c15c30540a4).

- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L11980)

  **Call shape [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L11980):**

  ```lm2
  number\float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_432477f7a1b7ed24).

- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L11986)

  **Call shape [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L11986):**

  ```lm2
  number\float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_eedc30f6086699d9).

<a id="family-f32-3"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L12106)

  **Call shape [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L12106):**

  ```lm2
  number\float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1c243ee297004c7e).

- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L12112)

  **Call shape [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L12112):**

  ```lm2
  number\float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_906bc918952e7d7c).

- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L12118)

  **Call shape [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L12118):**

  ```lm2
  number\float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6610eaaa4e6c7374).

- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12143)

  **Call shape [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12143):**

  ```lm2
  number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_134c0c119f596a27).

- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L12124)

  **Call shape [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L12124):**

  ```lm2
  number\float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_38a8e6fe8acdfb48).

- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L12130)

  **Call shape [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L12130):**

  ```lm2
  number\float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_59569f001979613b).

<a id="family-f64-3"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L12250)

  **Call shape [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L12250):**

  ```lm2
  number\float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6be15be8fda95332).

- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L12256)

  **Call shape [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L12256):**

  ```lm2
  number\float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d4957181f28596f8).

- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L12262)

  **Call shape [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L12262):**

  ```lm2
  number\float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_9420b1b8c354b179).

- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12287)

  **Call shape [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12287):**

  ```lm2
  number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_d1e7aa96cf23a65d).

- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L12268)

  **Call shape [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L12268):**

  ```lm2
  number\float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_8aa8e33ed3f113fd).

- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L12274)

  **Call shape [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L12274):**

  ```lm2
  number\float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_1b5a96a2a6076c40).

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Number whose square root is computed. |
| `arg2` | Output representation in `extF80M_sqrt` and `f128M_sqrt`; other forms return the value directly. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13555)

  **Call shape [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13555):**

  ```lm2
  number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6e187ecc809b35af).

- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11676)

  **Call shape [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11676):**

  ```lm2
  number\float\softfloat\extF80_sqrt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_60b84e9cfac9b587).

- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13757)

  **Call shape [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13757):**

  ```lm2
  number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_c9458016fc81db43).

- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11807)

  **Call shape [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11807):**

  ```lm2
  number\float\softfloat\f128_sqrt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_5ff6f7af24468277).

- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11951)

  **Call shape [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11951):**

  ```lm2
  number\float\softfloat\f16_sqrt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c9d879d129b7849).

- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12095)

  **Call shape [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12095):**

  ```lm2
  number\float\softfloat\f32_sqrt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_da15f789be9e1d22).

- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12239)

  **Call shape [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12239):**

  ```lm2
  number\float\softfloat\f64_sqrt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_f43747a304a4ec1f).

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `arg1` — IEEE 754 flag bitmask added to the current SoftFloat exception state.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L12725)

  ---------------------------------------------------------------------------- | Raises the exceptions specified by `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Call shape [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L12725):**

  ```lm2
  number\float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [softfloat_raiseFlags.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L40) · [softfloat.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#method-capi_6c03e5dc42ae5b4e).

[All operator groups](../operators.en.md)
