# Conversion and formatting

Conversion and formatting — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Choose source and destination representations: text, an integer, an encoded decimal format or a value with configurable precision. Output-buffer size and rounding context belong to the selected conversion.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3359) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6363) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Context whose rounding mode or status is read/modified. |
| `arg2` | New rounding mode, status flags or their text name, as specified by `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L5909)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextGetRounding(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5e2cb9251bf7022).

- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L5918)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextGetStatus(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_674e4e21cf941e37).

- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4212)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextSetRounding(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6fe45db96b355dd1).

- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4249)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextSetStatus(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91c6a5d7ad010199).

- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4224)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a5387950c4e0e44a).

- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4230)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromStringQuiet(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d2bb62770d6c37c6).

- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4255)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextSetStatusQuiet(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a94f002b7163f6e).

- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L3377)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextStatusToString(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c71bc50fc8d7dca2).

- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L3700)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decContextTestEndian(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decContext.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ccd6f7c45cce979e).

<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L3417)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleClassString(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_58a8fdece990688d).

- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4315)

  Utilities and conversions, extractors, etc.)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L58) · [decDouble.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_524743201b16b06f).

- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4298)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36cf41fa25818e0f).

- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4329)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_af51c4a249ca3684).

- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4336)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_26f5079771c4c267).

- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4350)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d435912bf867284d).

- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4731)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5119b9490698e524).

- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4705)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3616e30f80687432).

- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3809)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8cc4a09f027a89d9).

- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3398)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleGetExponent(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e3e66e0357ed90f).

- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4719)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_021b94c1761dfde4).

- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4745)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e40b02f1737c3cf6).

- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3723)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleShow(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_109c66eb999af4c4).

- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3790)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_290e0a6c1e585755).

- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3821)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a82adc9ec62aa01).

- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3737)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2fb30dd9fa691868).

- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3744)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cde5c427736c1c1b).

- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4660)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cfc16077f99843a7).

- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4589)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_233eabadce4a6f8e).

- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3797)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_61af29be22baee9a).

- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3827)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e935c1108fb259f).

- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3757)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b4240de2602d6544).

- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3764)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c92702c116dc820c).

- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3776)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleToWider(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91b2d0614845c9f9).

- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5837)

  decNumber conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L74) · [decimal64.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4aafd1953b532f3b).

- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5822)

  String conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L69) · [decimal64.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9dbe4699655c028c).

- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4166)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64ToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bcceacd8f4e689f9).

- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4154)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64ToNumber(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2a15a16da9f5038a).

- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4172)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64ToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f18520962ce3fbbc).

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |
| `result`, `a`, `dec` | In mpdecimal, `result` receives the converted number and `a`/`dec` supplies the source. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | String or digit array, length/sign, output buffer and conversion format/radix. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3367)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberClassToString(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bd038f274daf88e).

- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4758)

  Conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberFromInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L98) · [decNumber.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a11de71ff6110661).

- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4772)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cd925b4b9fb536c1).

- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5184)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_085f6cd256db992e).

- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3887)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberGetBCD(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_59ebd4d203e4d590).

- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L5172)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberSetBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7618bd67b05fd75a).

- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3899)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_808fa7a4ed45747b).

- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3852)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_950d09c9247538d6).

- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4921)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b2f0ce86c8ecfa2).

- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4928)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7baff53195532044).

- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3905)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e6d2118bf042bb2e).

- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3875)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberToUInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b25980f4583e47c0).

- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5866)

  Conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decPackedFromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decPacked.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L46) · [decPacked.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_695c0b8d0368871a).

- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L4188)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decPackedToNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decPacked.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f60686a060749105).

- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3712)

  Private generic (utility) routine

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decShowNum(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumberLocal.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L352) · [decNumberLocal.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_39c38906bbbe35dd).

- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L6436)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\as_uint128_triple(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a40066e5124980e8).

- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L6703)

  coefficient size needed to store 'digits'

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\digits_to_size(digits := input_digits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2ebf9001f6855f8).

- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L9620)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\export_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13ce664c69c3655c).

- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L9659)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\export_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a144a1d01f65d62).

- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L6814)

  Signaling wrappers for the quiet functions in mpdecimal.c.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\format(dec := input_dec; fmt := input_fmt; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7b783662234827b7).

- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L7092)

  output to a file

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\fprint(file := input_file; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d38f4f547251826e).

- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L9084)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\from_uint128_triple(result := input_result; triple := input_triple; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1bbb20a34c40ade4).

- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L6921)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_i32(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_435e1aecebe478d0).

- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L6932)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_i64(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0afad6e2901594f6).

- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L6944)

  convert mpd to signed integer

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_ssize(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5242fb07e1bc2329).

- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L6972)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_u32(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b6b75c11601fb0b).

- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L6983)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_u64(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_712d27a88a56aeaa).

- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L6961)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\get_uint(a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_70c1fc322c4abf05).

- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L6416)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getclamp(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13172771ffe6e2ab).

- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L6421)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getcr(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_145070c7718f46fe).

- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L6383)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getemax(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6fedd5139b965241).

- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L6388)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getemin(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a1f18758f1a2cb7).

- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L6393)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getprec(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08b7c7e3c17d284b).

- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L6426)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getround(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7c729c39c08813ba).

- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L6402)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\getstatus(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff82cbb5d5755068).

- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L6407)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\gettraps(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_529227235a96e38d).

- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L9126)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\import_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08e799d296751bd7).

- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L9145)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\import_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eccd2c01e9a87a8f).

- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9586)

  print conditions to buffer, in list form

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\lsnprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags; flag_string := input_flag_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e760e0d7a553359f).

- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L9602)

  print signals to buffer, in list form

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\lsnprint_signals(dest := input_dest; nmemb := input_nmemb; flags := input_flags; signal_string := input_signal_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_36313788b7d65c73).

- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7218)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\parse_fmt_str(spec := input_spec; fmt := input_fmt; caps := input_caps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a808ad21e2c84351).

- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L6658)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\print(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8aadd68b829eada2).

- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L9641)

  Convert an integer mpd_t to a multiprecision integer with base <= 2**16. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qexport_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9647db99b3d1b28f).

- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L9680)

  Convert an integer mpd_t to a multiprecision integer with base<=UINT32_MAX. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qexport_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0805eaa8914e5267).

- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L6845)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qformat(dec := input_dec; fmt := input_fmt; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9debdd19922f91b2).

- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L6785)

  Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qformat_spec(dec := input_dec; spec := input_spec; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_decd3c79bbfa1a25).

- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L6996)

  quietly get an int32_t from a decimal

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_i32(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e35051f12bc7545).

- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7008)

  quietly get an int64_t from a decimal

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_i64(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_41254ebc3e87e90a).

- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7020)

  quietly get a C integer type from an mpd_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_ssize(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17241ea38e45538a).

- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7051)

  quietly get a uint32_t from a decimal

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_u32(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_dc79ed094fd93a9a).

- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7063)

  quietly get a uint64_t from a decimal

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_u64(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e1fc065c9085093b).

- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7039)

  Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qget_uint(dec := input_dec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d90f35955c7ddbdf).

- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L9107)

  Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qimport_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_28e1cc46235459ac).

- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L9168)

  Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qimport_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2d674b5c4eb091cc).

- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8361)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qround_to_int(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6ac06cb7ec3cc9c9).

- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8369)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qround_to_intx(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8956a9c8b7048a50).

- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7234)

  quietly set a decimal from an int32_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_30a11435d6e09686).

- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7279)

  quietly set a decimal from an int64_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e90730f1fcd7cc7e).

- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7322)

  quietly set a decimal from an int64_t, use a maxcontext for conversion

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_i64_exact(result := input_result; a := input_a; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c79286b082b0cf21).

- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9198)

  quietly assign a C integer type to an mpd_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a477bc711ace37b5).

- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7338)

  assignment from a string

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_string(dec := input_dec; s := input_s; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b790c46b3c00b5e5).

- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7365)

  convert a character string to a decimal, use a maxcontext for conversion

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_string_exact(dec := input_dec; s := input_s; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c6a984297435eba).

- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L9349)

  quietly set a decimal from a uint32_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac12e26543937568).

- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L9408)

  quietly set a decimal from a uint64_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_beabe232dc00a5ce).

- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L9451)

  quietly set a decimal from a uint64_t, use a maxcontext for conversion

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_u64_exact(result := input_result; a := input_a; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b38e775e5300a3e0).

- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L9302)

  quietly set a decimal from an mpd_uint_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e47ba39072b00e2).

- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7187)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetclamp(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7bc1d0ca456c40b5).

- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7193)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetcr(ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b3defecdc90d59ac).

- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7104)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetemax(ctx := input_ctx; emax := input_emax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_badf01ca7f5be8f3).

- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7115)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetemin(ctx := input_ctx; emin := input_emin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0dfc82c6c596b814).

- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7126)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetprec(ctx := input_ctx; prec := input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5629f1f936262237).

- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7204)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetround(ctx := input_ctx; newround := input_newround)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb307872f0d6af7).

- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7148)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsetstatus(ctx := input_ctx; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_00050a387be62d53).

- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7154)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsettraps(ctx := input_ctx; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_33ac85a9f1945ec6).

- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7243)

  quietly set a static decimal from an int32_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e163903178c6d215).

- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7288)

  quietly set a static decimal from an int64_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13254895d9bdcdab).

- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9207)

  quietly assign a C integer type to an mpd_t with a static coefficient

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cebec6b55f2d282).

- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L9358)

  quietly set a static decimal from a uint32_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_811b08b4f675a6e2).

- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L9417)

  quietly set a static decimal from a uint64_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e942bb9198ed978d).

- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L9311)

  quietly set a static decimal from an mpd_uint_t

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f37720e9e6a0f6bf).

- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9018)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\round_to_int(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_86352a1681e974ab).

- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9025)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\round_to_intx(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b9c598e307f2610e).

- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L9808)

  Set data to const

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_const_data(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7cdd6d59b4a78de9).

- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L9814)

  Set to dynamic

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_dynamic(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_696c1de3b48d09ac).

- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L9820)

  Set data to dynamic

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_dynamic_data(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7fa2e124afca33ec).

- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L9463)

  Set flags, preserving memory attributes.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_flags(result := input_result; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a879a9d551a11b3).

- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7256)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_i32(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_06e17d7748be1163).

- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7301)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_i64(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb87744862b1323b).

- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L9826)

  Set infinity

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_infinity(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c9572159f27bf97).

- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L9832)

  Set to negative

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_negative(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fb680819e2214c44).

- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L9838)

  Set to positive

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_positive(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_62db07bba1f38cc0).

- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L9844)

  Set qNaN

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_qnan(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c2f97f04a02f75a1).

- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L9850)

  Set data to shared

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_shared_data(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_845fb43957813535).

- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L9474)

  Set sign

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_sign(result := input_result; sign := input_sign)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcabcce5036cb73e).

- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L9856)

  Set sNaN

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_snan(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f0371a9040fc06d).

- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L9221)

  set mpd from signed integer

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_ssize(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a209d3fa84fe84a6).

- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L9862)

  Set to static

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_static(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fe43a77da9c31e6d).

- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L9868)

  Set data to static

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_static_data(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99cd67865d0c4ad2).

- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7351)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_string(result := input_result; s := input_s; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb39b3f1d3245c8c).

- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L9371)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_u32(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fa9d843549a2d233).

- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L9430)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_u64(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ed1508852758315e).

- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L9325)

  set mpd from unsigned integer

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\set_uint(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c061783771108727).

- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L9874)

  set number of decimal digits in the coefficient

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\setdigits(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20c51e6173227caf).

- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L9392)

  set to NaN with error flags

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\seterror(result := input_result; flags := input_flags; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d984798d3580c9d6).

- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L6724)

  Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\setminalloc(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_449b5b3db138e472).

- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L9488)

  set a special with sign and type

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\setspecial(result := input_result; sign := input_sign; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_73e9658e26b13252).

- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9569)

  print conditions to buffer, separated by spaces

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\snprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2f8fb6fa09f49f91).

- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7263)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_i32(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99e68c4ab8f4d054).

- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7308)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_i64(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_43d6f20a463f848f).

- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9229)

  set static mpd from signed integer

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_ssize(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3d124cfe6ed39ab2).

- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L9378)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_u32(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db361987e08c9cc8).

- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L9437)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_u64(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_03cd21ef3f5b8a7f).

- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L9333)

  set static mpd from unsigned integer

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sset_uint(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c380eb506f2570ac).

- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L6902)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\to_eng(dec := input_dec; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_be3b64fd80f351ac).

- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L9694)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\to_eng_size(res := input_res; dec := input_dec; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_27bc65fbb08e2ac4).

- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L6909)

  output to a string

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\to_sci(dec := input_dec; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c66a0b2cee26d33b).

- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L9701)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\to_sci_size(res := input_res; dec := input_dec; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb338f5ca9b58195).

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L3541)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadClassString(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_922396eebd770d02).

- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5234)

  Utilities and conversions, extractors, etc.)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L82) · [decQuad.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_72816b36f55f256d).

- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5196)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d384c570acc8ebe3).

- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5210)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dc732c1322a4da4c).

- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5217)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_49daef7eacc123c6).

- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5248)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_05207857cfaa479e).

- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5615)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a1c7d2bb66cd75c5).

- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3990)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6832a3cedc6ae7c0).

- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3522)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadGetExponent(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3d485108e85aacfe).

- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5603)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e873aac6e620efdd).

- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5629)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4d4ee9961f2b3304).

- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3916)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadShow(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_33473a4a5ecaf158).

- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3971)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d4aabec026564d22).

- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L4002)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_37dde2db560afc79).

- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3930)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b5dc7f8c8dc8a87).

- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3937)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac8274b712698ae7).

- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5589)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bba5e66210bf5b1c).

- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5472)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7a3af058ae375a9d).

- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3978)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_575d78feb4daf59f).

- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L4008)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_418ecba25574ac32).

- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3950)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_82b8da62336bfa72).

- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3957)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b7a12e2de3a5afd1).

- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5753)

  decNumber conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L72) · [decimal128.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_95431fe9de508da7).

- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5738)

  String conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L67) · [decimal128.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c38a5d3b10539a7b).

- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4106)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128ToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b9586f949d78839a).

- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4094)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128ToNumber(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91a0d1217b142049).

- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4112)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128ToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e2f2e264928b8e15).

<a id="family-decimal32"></a>
### decimal32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5646)

  Utilities (binary argument(s) or result, extractors, etc.)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L56) · [decSingle.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cf976dca26a472ef).

- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5660)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bcdf1cfccd7c656).

- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5667)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_602b65b8b50cf3a9).

- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5681)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ad0fd95341f5dd91).

- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5695)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_03a60060eb3b26b2).

- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4064)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f93ff981eb41c900).

- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3635)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleGetExponent(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8520f675cf5f8b55).

- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5709)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc20bf1a11dcc32e).

- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5723)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19b6ab2c1f7a875d).

- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L4019)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleShow(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0eb08595f8565dbe).

- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4045)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0113dadab6370ce3).

- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4076)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9559c02dfa211e84).

- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4052)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_079be26c5df97cb1).

- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4082)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2263f3ddd7255a59).

- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4031)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decSingleToWider(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a112334e94791ebc).

- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5795)

  decNumber conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L72) · [decimal32.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0efa4c72367f9cdb).

- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5780)

  String conversions

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L67) · [decimal32.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5a7e94343a976f3).

- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4136)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32ToEngString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a14a53fe85953cb).

- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4124)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32ToNumber(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8efa091a8ee2e453).

- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4142)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32ToString(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c2831c7d932e9b11).

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
