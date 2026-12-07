# Arithmetic

Arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Arithmetic uses the selected precision and rounding mode. Division, integer division and remainder produce different results; FMA combines multiplication and addition with one final rounding.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3359) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6363) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-arithmetic"></a>
## Arithmetic


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4604)

  Computational (result is a decDouble)

  **Call shape [`decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4604):**

  ```lm2
  number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L82) · [decDouble.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_884790423f84e797).

- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4412)

  **Call shape [`decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4412):**

  ```lm2
  number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36a4f31cea9c97bd).

- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4445)

  **Call shape [`decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4445):**

  ```lm2
  number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86) · [decBasic.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f4ddd7d78ce7947).

- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4453)

  **Call shape [`decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4453):**

  ```lm2
  number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87) · [decBasic.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5db588c0dbc6f3d9).

- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4396)

  **Call shape [`decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4396):**

  ```lm2
  number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88) · [decBasic.c:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12b474623e05e9f9).

- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4611)

  **Call shape [`decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4611):**

  ```lm2
  number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89) · [decBasic.c:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_89b6ac35ada267f0).

- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4493)

  **Call shape [`decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4493):**

  ```lm2
  number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96) · [decBasic.c:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a4ee95e031186d8).

- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4646)

  **Call shape [`decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4646):**

  ```lm2
  number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101) · [decBasic.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_738b98cc0c1c4be7).

- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4525)

  **Call shape [`decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4525):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104) · [decBasic.c:3219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_378253727df59869).

- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4533)

  **Call shape [`decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4533):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105) · [decBasic.c:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e086ad74fbd2ba29).

- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4565)

  **Call shape [`decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4565):**

  ```lm2
  number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109) · [decBasic.c:3450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f2a555bf957fcad1).

- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L5928)

  **Call shape [`decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L5928):**

  ```lm2
  number\decimal\decnumber\decDoubleZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c75196c69b78055a).

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `c`, `result`, `q`, `r` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L4829)

  Operators and elementary functions

  **Call shape [`decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L4829):**

  ```lm2
  number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L109) · [decNumber.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e79e3cdf0f5aa609).

- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L4966)

  This just calls the routine shared with Subtract

  **Call shape [`decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L4966):**

  ```lm2
  number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L758) · [decNumber.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2e1fc3233e6498ba).

- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5014)

  **Call shape [`decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5014):**

  ```lm2
  number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117) · [decNumber.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f48797d23663d75).

- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5022)

  **Call shape [`decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5022):**

  ```lm2
  number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118) · [decNumber.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_52429a8c0d43bf1f).

- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L4814)

  **Call shape [`decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L4814):**

  ```lm2
  number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120) · [decNumber.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a640bd3db377046c).

- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L4843)

  **Call shape [`decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L4843):**

  ```lm2
  number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121) · [decNumber.c:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6326a713faa602d5).

- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5062)

  **Call shape [`decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5062):**

  ```lm2
  number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130) · [decNumber.c:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a8588dcde5585a0).

- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L4900)

  **Call shape [`decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L4900):**

  ```lm2
  number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133) · [decNumber.c:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9f7849a6b5e5aafa).

- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5102)

  **Call shape [`decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5102):**

  ```lm2
  number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137) · [decNumber.c:2384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a84f88b7919600b).

- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5110)

  **Call shape [`decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5110):**

  ```lm2
  number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138) · [decNumber.c:2407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e94fca15ee372726).

- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5150)

  **Call shape [`decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5150):**

  ```lm2
  number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145) · [decNumber.c:3136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_174a33509817b343).

- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L5944)

  Memset is not used as it is much slower in some environments.

  **Call shape [`decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L5944):**

  ```lm2
  number\decimal\decnumber\decNumberZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.c:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3585) · [decNumber.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_77e9bdf974669374).

- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L8892)

  **Call shape [`mpd_abs`](../../docs/core_catalog/bindings/number.lm2#L8892):**

  ```lm2
  number\decimal\mpdecimal\abs(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_54c0703bc5f4dc8d).

- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L6955)

  **Call shape [`mpd_abs_uint`](../../docs/core_catalog/bindings/number.lm2#L6955):**

  ```lm2
  number\decimal\mpdecimal\abs_uint(input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d83777c31763d2b4).

- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L7724)

  **Call shape [`mpd_add`](../../docs/core_catalog/bindings/number.lm2#L7724):**

  ```lm2
  number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d87a24f4dd762bd7).

- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L7567)

  **Call shape [`mpd_add_i32`](../../docs/core_catalog/bindings/number.lm2#L7567):**

  ```lm2
  number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68ad8e1a4e9c673c).

- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L7433)

  **Call shape [`mpd_add_i64`](../../docs/core_catalog/bindings/number.lm2#L7433):**

  ```lm2
  number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff35a1f3c059c417).

- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8439)

  **Call shape [`mpd_add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8439):**

  ```lm2
  number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5ab9787ad4aaa6f6).

- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L8803)

  **Call shape [`mpd_add_u32`](../../docs/core_catalog/bindings/number.lm2#L8803):**

  ```lm2
  number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_934ac655faad512b).

- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L8842)

  **Call shape [`mpd_add_u64`](../../docs/core_catalog/bindings/number.lm2#L8842):**

  ```lm2
  number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d6030886b3dd0a2d).

- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L8400)

  **Call shape [`mpd_add_uint`](../../docs/core_catalog/bindings/number.lm2#L8400):**

  ```lm2
  number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_47dc88f2ac17b13d).

- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7164)

  **Call shape [`mpd_addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7164):**

  ```lm2
  number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_05f50e34b898f9de).

- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L6518)

  1 if dec is positive, -1 if dec is negative

  **Call shape [`mpd_arith_sign`](../../docs/core_catalog/bindings/number.lm2#L6518):**

  ```lm2
  number\decimal\mpdecimal\arith_sign(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2be2cd5f09d47060).

- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L7649)

  **Call shape [`mpd_div`](../../docs/core_catalog/bindings/number.lm2#L7649):**

  ```lm2
  number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_60e1bbab199aaa2e).

- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L7575)

  **Call shape [`mpd_div_i32`](../../docs/core_catalog/bindings/number.lm2#L7575):**

  ```lm2
  number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4087326395df3b88).

- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L7441)

  **Call shape [`mpd_div_i64`](../../docs/core_catalog/bindings/number.lm2#L7441):**

  ```lm2
  number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_450753ba58feee93).

- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8447)

  **Call shape [`mpd_div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8447):**

  ```lm2
  number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_34bd045475ff1594).

- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L8811)

  **Call shape [`mpd_div_u32`](../../docs/core_catalog/bindings/number.lm2#L8811):**

  ```lm2
  number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b7f6baae61fd6c0d).

- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L8850)

  **Call shape [`mpd_div_u64`](../../docs/core_catalog/bindings/number.lm2#L8850):**

  ```lm2
  number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b42ee3d1a7292eef).

- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L8408)

  **Call shape [`mpd_div_uint`](../../docs/core_catalog/bindings/number.lm2#L8408):**

  ```lm2
  number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1ef91d7a09b0ec73).

- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L7657)

  **Call shape [`mpd_divint`](../../docs/core_catalog/bindings/number.lm2#L7657):**

  ```lm2
  number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb54c979b38dde56).

- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L9542)

  **Call shape [`mpd_divmod`](../../docs/core_catalog/bindings/number.lm2#L9542):**

  ```lm2
  number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d7be5b6faaabec8e).

- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L7875)

  **Call shape [`mpd_fma`](../../docs/core_catalog/bindings/number.lm2#L7875):**

  ```lm2
  number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_01bc734b808fcb23).

- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L8948)

  **Call shape [`mpd_invert`](../../docs/core_catalog/bindings/number.lm2#L8948):**

  ```lm2
  number\decimal\mpdecimal\invert(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac06d3393d94ae30).

- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L7780)

  **Call shape [`mpd_mul`](../../docs/core_catalog/bindings/number.lm2#L7780):**

  ```lm2
  number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_658171793694bd94).

- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L7583)

  **Call shape [`mpd_mul_i32`](../../docs/core_catalog/bindings/number.lm2#L7583):**

  ```lm2
  number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7d4fbb46411386b2).

- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L7449)

  **Call shape [`mpd_mul_i64`](../../docs/core_catalog/bindings/number.lm2#L7449):**

  ```lm2
  number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6dfc76af2e264aa9).

- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8455)

  **Call shape [`mpd_mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8455):**

  ```lm2
  number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7163c5353185566f).

- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L8819)

  **Call shape [`mpd_mul_u32`](../../docs/core_catalog/bindings/number.lm2#L8819):**

  ```lm2
  number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b7c6b1492f30dbf).

- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L8858)

  **Call shape [`mpd_mul_u64`](../../docs/core_catalog/bindings/number.lm2#L8858):**

  ```lm2
  number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93dce99ed77f0eba).

- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8416)

  **Call shape [`mpd_mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8416):**

  ```lm2
  number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8fddc64a4c26fa30).

- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L9004)

  **Call shape [`mpd_plus`](../../docs/core_catalog/bindings/number.lm2#L9004):**

  ```lm2
  number\decimal\mpdecimal\plus(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3cf0f91b99ff1b71).

- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L8240)

  The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

  **Call shape [`mpd_qabs`](../../docs/core_catalog/bindings/number.lm2#L8240):**

  ```lm2
  number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b99290af41e6056e).

- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7032)

  Same as above, but gets the absolute value, i.e. the sign is ignored.

  **Call shape [`mpd_qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7032):**

  ```lm2
  number\decimal\mpdecimal\qabs_uint(input_dec input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71229a12ce10b866).

- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L8047)

  Add a and b.

  **Call shape [`mpd_qadd`](../../docs/core_catalog/bindings/number.lm2#L8047):**

  ```lm2
  number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b79dfc9443157755).

- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L7475)

  Add decimal and int32_t.

  **Call shape [`mpd_qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L7475):**

  ```lm2
  number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_606e3e1110cf4caa).

- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L7522)

  Add decimal and int64_t.

  **Call shape [`mpd_qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L7522):**

  ```lm2
  number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_883b11bcdea005c4).

- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8568)

  Add decimal and mpd_ssize_t.

  **Call shape [`mpd_qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8568):**

  ```lm2
  number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e0f96347066959b0).

- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L8759)

  Add decimal and uint32_t.

  **Call shape [`mpd_qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L8759):**

  ```lm2
  number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ddd8e28f7c76f34b).

- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L8711)

  Add decimal and uint64_t.

  **Call shape [`mpd_qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L8711):**

  ```lm2
  number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3ca6baf373ac8d93).

- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8663)

  Add decimal and mpd_uint_t.

  **Call shape [`mpd_qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8663):**

  ```lm2
  number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b0dfb4fa5a0cb834).

- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L7967)

  Divide a by b.

  **Call shape [`mpd_qdiv`](../../docs/core_catalog/bindings/number.lm2#L7967):**

  ```lm2
  number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_675e1a28f6926ab4).

- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L7485)

  Divide decimal by int32_t.

  **Call shape [`mpd_qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L7485):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff9f4e346eb8a039).

- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L7532)

  Divide decimal by int64_t.

  **Call shape [`mpd_qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L7532):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ca1392721b2366b2).

- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8578)

  Divide decimal by mpd_ssize_t.

  **Call shape [`mpd_qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8578):**

  ```lm2
  number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_016297d8bbf3779c).

- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L8769)

  Divide decimal by uint32_t.

  **Call shape [`mpd_qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L8769):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db968b725c18c373).

- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L8721)

  Divide decimal by uint64_t.

  **Call shape [`mpd_qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L8721):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb3d7b071d5a085).

- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8673)

  Divide decimal by mpd_uint_t.

  **Call shape [`mpd_qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8673):**

  ```lm2
  number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3cb76cb8e47cd87).

- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L7976)

  **Call shape [`mpd_qdivint`](../../docs/core_catalog/bindings/number.lm2#L7976):**

  ```lm2
  number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6bf299916a8ad17c).

- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L9525)

  Integer division with remainder.

  **Call shape [`mpd_qdivmod`](../../docs/core_catalog/bindings/number.lm2#L9525):**

  ```lm2
  number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_340202c4d1e70c89).

- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L7911)

  Fused multiply-add: (a * b) + c, with a single final rounding.

  **Call shape [`mpd_qfma`](../../docs/core_catalog/bindings/number.lm2#L7911):**

  ```lm2
  number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ec520e2df1f1eab2).

- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L8109)

  Multiply a and b.

  **Call shape [`mpd_qmul`](../../docs/core_catalog/bindings/number.lm2#L8109):**

  ```lm2
  number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d863b5fe7cab85b2).

- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L7494)

  **Call shape [`mpd_qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L7494):**

  ```lm2
  number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_19d79e50d213d26b).

- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L7542)

  Multiply decimal and int64_t.

  **Call shape [`mpd_qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L7542):**

  ```lm2
  number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac9baed4b96110e0).

- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8588)

  Multiply decimal and mpd_ssize_t.

  **Call shape [`mpd_qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8588):**

  ```lm2
  number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e29d02cfcb3c6b0).

- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L8778)

  **Call shape [`mpd_qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L8778):**

  ```lm2
  number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f919e037927ea8c).

- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L8731)

  Multiply decimal and uint64_t.

  **Call shape [`mpd_qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L8731):**

  ```lm2
  number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_49006c534c2dcd4a).

- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8683)

  Multiply decimal and mpd_uint_t.

  **Call shape [`mpd_qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8683):**

  ```lm2
  number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_75a1678993e9aeb6).

- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L8345)

  Like the plus operator.

  **Call shape [`mpd_qplus`](../../docs/core_catalog/bindings/number.lm2#L8345):**

  ```lm2
  number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6466e823e524dba1).

- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L7992)

  **Call shape [`mpd_qrem`](../../docs/core_catalog/bindings/number.lm2#L7992):**

  ```lm2
  number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1673691791886939).

- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L8001)

  **Call shape [`mpd_qrem_near`](../../docs/core_catalog/bindings/number.lm2#L8001):**

  ```lm2
  number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_df72f2e9d547c6ed).

- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L8180)

  Subtract b from a.

  **Call shape [`mpd_qsub`](../../docs/core_catalog/bindings/number.lm2#L8180):**

  ```lm2
  number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5fc2e21609a0d300).

- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L7504)

  Subtract int32_t from decimal.

  **Call shape [`mpd_qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L7504):**

  ```lm2
  number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_424ad2423d51f09d).

- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L7552)

  Subtract int64_t from decimal.

  **Call shape [`mpd_qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L7552):**

  ```lm2
  number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bf4435d33ecb474c).

- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8598)

  Subtract mpd_ssize_t from decimal.

  **Call shape [`mpd_qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8598):**

  ```lm2
  number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0c89616659ab257a).

- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L8788)

  Subtract uint32_t from decimal.

  **Call shape [`mpd_qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L8788):**

  ```lm2
  number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_373a884711400340).

- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L8741)

  Subtract uint64_t from decimal.

  **Call shape [`mpd_qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L8741):**

  ```lm2
  number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4dc04436fb9438c7).

- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8693)

  Subtract mpd_uint_t from decimal.

  **Call shape [`mpd_qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8693):**

  ```lm2
  number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b5f3e8fdb2876bb).

- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L7671)

  **Call shape [`mpd_rem`](../../docs/core_catalog/bindings/number.lm2#L7671):**

  ```lm2
  number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_930566aece8b5697).

- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L7679)

  **Call shape [`mpd_rem_near`](../../docs/core_catalog/bindings/number.lm2#L7679):**

  ```lm2
  number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3dfa222a01b0454).

- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L7836)

  **Call shape [`mpd_sub`](../../docs/core_catalog/bindings/number.lm2#L7836):**

  ```lm2
  number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17e994e2adea7842).

- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L7591)

  **Call shape [`mpd_sub_i32`](../../docs/core_catalog/bindings/number.lm2#L7591):**

  ```lm2
  number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6c7b4439dea41840).

- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L7457)

  **Call shape [`mpd_sub_i64`](../../docs/core_catalog/bindings/number.lm2#L7457):**

  ```lm2
  number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf648ea1e37d78bf).

- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8463)

  **Call shape [`mpd_sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8463):**

  ```lm2
  number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_48eeae7501a0b7f7).

- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L8827)

  **Call shape [`mpd_sub_u32`](../../docs/core_catalog/bindings/number.lm2#L8827):**

  ```lm2
  number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f208c54809865e57).

- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L8866)

  **Call shape [`mpd_sub_u64`](../../docs/core_catalog/bindings/number.lm2#L8866):**

  ```lm2
  number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_11a7b35a18b2263b).

- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8424)

  **Call shape [`mpd_sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8424):**

  ```lm2
  number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7aedc756f877e822).

- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L9554)

  Fill destination with zeros

  **Call shape [`mpd_uint_zero`](../../docs/core_catalog/bindings/number.lm2#L9554):**

  ```lm2
  number\decimal\mpdecimal\uint_zero(input_dest input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d88161a96035c632).

- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L9880)

  set coefficient to zero or all nines

  **Call shape [`mpd_zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L9880):**

  ```lm2
  number\decimal\mpdecimal\zerocoeff(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_535f4954735a01ca).

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5533)

  Computational (result is a decQuad)

  **Call shape [`decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5533):**

  ```lm2
  number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L104) · [decQuad.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5262ae8b8c671a1c).

- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5295)

  **Call shape [`decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5295):**

  ```lm2
  number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_379eb11a7e629a62).

- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5328)

  **Call shape [`decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5328):**

  ```lm2
  number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108) · [decBasic.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_16bd22f7721edda2).

- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5336)

  **Call shape [`decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5336):**

  ```lm2
  number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109) · [decBasic.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dd0e1c78b59106cb).

- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5518)

  **Call shape [`decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5518):**

  ```lm2
  number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110) · [decBasic.c:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c15c8f260089248b).

- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5540)

  **Call shape [`decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5540):**

  ```lm2
  number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111) · [decBasic.c:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a57cd15b133a59f5).

- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5376)

  **Call shape [`decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5376):**

  ```lm2
  number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118) · [decBasic.c:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ff474e1d2976eccc).

- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5575)

  **Call shape [`decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5575):**

  ```lm2
  number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123) · [decBasic.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_11128a84c094657f).

- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5408)

  **Call shape [`decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5408):**

  ```lm2
  number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126) · [decBasic.c:3219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_41aed78c9356a4bf).

- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5416)

  **Call shape [`decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5416):**

  ```lm2
  number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127) · [decBasic.c:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_38902307f5ef3adf).

- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5448)

  **Call shape [`decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5448):**

  ```lm2
  number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131) · [decBasic.c:3450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8ce9940bce1ae040).

- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L5954)

  **Call shape [`decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L5954):**

  ```lm2
  number\decimal\decnumber\decQuadZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_eff61ca56b0e4818).

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — Mutable `decSingle` number into which `decSingleZero` writes zero.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L5964)

  **Call shape [`decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L5964):**

  ```lm2
  number\decimal\decnumber\decSingleZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decSingle.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_db5a651b988da88e).

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
