# Comparison and number classification

Comparison and number classification — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Numerical comparison, classification and total ordering of representations answer different questions. Operations account for special values including NaNs and infinities; total-order variants also order those representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3549) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6833) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L6068)

  Non-computational

  **Call shape [`decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L6068):**

  ```lm2
  number\decimal\decnumber\decDoubleClass(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decDouble.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L127) · [decDouble.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac31d07fe619328e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4551)

  Comparisons

  **Call shape [`decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4551):**

  ```lm2
  number\decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decDouble.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L114) · [decDouble.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e80856618a2dc53b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4559)

  **Call shape [`decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4559):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decDouble.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L116) · [decBasic.c:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e4a024fb58323a1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4486)

  **Call shape [`decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4486):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decDouble.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L117) · [decBasic.c:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df373fc79bf7b89b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4493)

  **Call shape [`decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4493):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decDouble.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L118) · [decBasic.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_43585de139fb4697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4500)

  **Call shape [`decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4500):**

  ```lm2
  number\decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decDouble.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L125) · [decBasic.c:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0506323f97833766).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6091)

  **Call shape [`decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6091):**

  ```lm2
  number\decimal\decnumber\decDoubleIsCanonical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decDouble.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L131) · [decBasic.c:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4a7f56397e24ee6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6096)

  **Call shape [`decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6096):**

  ```lm2
  number\decimal\decnumber\decDoubleIsFinite(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decDouble.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L132) · [decBasic.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_398a2b6688534158).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6101)

  **Call shape [`decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6101):**

  ```lm2
  number\decimal\decnumber\decDoubleIsInfinite(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decDouble.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L133) · [decBasic.c:2412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1ca5b3ed73203a21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6106)

  **Call shape [`decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6106):**

  ```lm2
  number\decimal\decnumber\decDoubleIsInteger(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decDouble.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L134) · [decBasic.c:2415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5cc161ad10837f8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6111)

  **Call shape [`decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6111):**

  ```lm2
  number\decimal\decnumber\decDoubleIsLogical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decDouble.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L135) · [decBasic.c:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12a28dbd936a32bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6116)

  **Call shape [`decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6116):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decDouble.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L136) · [decBasic.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_44a72f80968ce10c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6121)

  **Call shape [`decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6121):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNegative(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decDouble.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L137) · [decBasic.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_daa6dc5e7999144d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6126)

  **Call shape [`decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6126):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNormal(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decDouble.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L138) · [decBasic.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cc33c931d917a987).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6131)

  **Call shape [`decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6131):**

  ```lm2
  number\decimal\decnumber\decDoubleIsPositive(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decDouble.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L139) · [decBasic.c:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a56cc3076209d46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6136)

  **Call shape [`decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6136):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSignaling(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decDouble.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L140) · [decBasic.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8eaa789ff815b49e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6141)

  **Call shape [`decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6141):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSignalling(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decDouble.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L141) · [decBasic.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc4730646dcaa3da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6146)

  **Call shape [`decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6146):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSigned(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decDouble.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L142) · [decBasic.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df97131449046316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6151)

  **Call shape [`decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6151):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSubnormal(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decDouble.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L143) · [decBasic.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7d1b531edc0266d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6156)

  **Call shape [`decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6156):**

  ```lm2
  number\decimal\decnumber\decDoubleIsZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decDouble.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L144) · [decBasic.c:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7546796e9f90586a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4583)

  **Call shape [`decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4583):**

  ```lm2
  number\decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decDouble.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L91) · [decBasic.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2ce065a21db61d3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4591)

  **Call shape [`decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4591):**

  ```lm2
  number\decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decDouble.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L92) · [decBasic.c:2543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fa1213c6f40e529e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4599)

  **Call shape [`decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4599):**

  ```lm2
  number\decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decDouble.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L93) · [decBasic.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_10439ad64401696e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4607)

  **Call shape [`decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4607):**

  ```lm2
  number\decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decDouble.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L94) · [decBasic.c:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b6bfe87e5664498).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4731)

  **Call shape [`decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4731):**

  ```lm2
  number\decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decDouble.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L95) · [decBasic.c:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b6b96432816e3d0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6049)

  **Call shape [`decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6049):**

  ```lm2
  number\decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decDouble.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L146) · [decBasic.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_de9c8b8a5f57a236).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6338)

  Format-dependent utilities

  **Call shape [`decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6338):**

  ```lm2
  number\decimal\decnumber\decimal64IsCanonical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decimal64.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-462)

  Source: [decimal64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L79) · [decimal64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9c772766a00cc46f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |
| `a`, `b`, `dec`, `result`, `nanresult` | In mpdecimal, `a`/`b` are compared values and `dec` the predicate input; `result` receives a decimal result and `nanresult` a NaN-comparison result. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3927)

  Utilities

  **Call shape [`decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3927):**

  ```lm2
  number\decimal\decnumber\decNumberClass(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3297)

  Source: [decNumber.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L150) · [decNumber.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_975d5892d3a7c2ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4962)

  **Call shape [`decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4962):**

  ```lm2
  number\decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-853)

  Source: [decNumber.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L113) · [decNumber.c:846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_48a8fb30259da612).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4970)

  **Call shape [`decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4970):**

  ```lm2
  number\decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-873)

  Source: [decNumber.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L114) · [decNumber.c:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dcc5568685397e91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4979)

  **Call shape [`decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4979):**

  ```lm2
  number\decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-894)

  Source: [decNumber.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L115) · [decNumber.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9d9d1561aa80c83d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4988)

  **Call shape [`decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4988):**

  ```lm2
  number\decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-915)

  Source: [decNumber.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L116) · [decNumber.c:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_295b071c8af3b68f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4903)

  **Call shape [`decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4903):**

  ```lm2
  number\decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3432)

  Source: [decNumber.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L156) · [decNumber.c:3425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_240244022eaff9d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3939)

  Functions for testing decNumbers (normality depends on context)

  **Call shape [`decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3939):**

  ```lm2
  number\decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3514)

  Source: [decNumber.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L164) · [decNumber.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_406b3dd40005bc77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3945)

  **Call shape [`decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3945):**

  ```lm2
  number\decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3534)

  Source: [decNumber.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L166) · [decNumber.c:3530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_64b5c74b6749fbcd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L5014)

  **Call shape [`decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L5014):**

  ```lm2
  number\decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1532)

  Source: [decNumber.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L125) · [decNumber.c:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_99f1effb978a4964).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5023)

  **Call shape [`decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5023):**

  ```lm2
  number\decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1555)

  Source: [decNumber.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L126) · [decNumber.c:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f3d8c1a3fb1c5518).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L5032)

  **Call shape [`decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L5032):**

  ```lm2
  number\decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1578)

  Source: [decNumber.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L127) · [decNumber.c:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_064f0f7cdf65754d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L5041)

  **Call shape [`decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L5041):**

  ```lm2
  number\decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1601)

  Source: [decNumber.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L128) · [decNumber.c:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b36e0c0f89b2ffe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5226)

  **Call shape [`decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5226):**

  ```lm2
  number\decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1626)

  Source: [decNumber.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L129) · [decNumber.c:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e1df28337a7e007f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4910)

  **Call shape [`decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4910):**

  ```lm2
  number\decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2571)

  Source: [decNumber.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L141) · [decNumber.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e19b2e669755bdc0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L9555)

  **Call shape [`mpd_check_nan`](../../docs/core_catalog/bindings/number.lm2#L9555):**

  ```lm2
  number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-96)

  Source: [mpdecimal.h.in:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fc7cb7e461644a1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L9306)

  **Call shape [`mpd_check_nans`](../../docs/core_catalog/bindings/number.lm2#L9306):**

  ```lm2
  number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-107)

  Source: [mpdecimal.h.in:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_238596d59f321874).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\class`](../../docs/core_catalog/bindings/number.lm2#L7014)

  Class of an operand. Returns a pointer to the constant name.

  **Call shape [`mpd_class`](../../docs/core_catalog/bindings/number.lm2#L7014):**

  ```lm2
  number\decimal\mpdecimal\class(input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2770)

  Source: [mpdecimal.c:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2768) · [mpdecimal.h.in:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_210e99190114787b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L7070)

  **Call shape [`mpd_cmp`](../../docs/core_catalog/bindings/number.lm2#L7070):**

  ```lm2
  number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-465)

  Source: [mpdecimal.h.in:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f8f815a30849e2a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10706)

  Compare the operands using a total order.

  **Call shape [`mpd_cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10706):**

  ```lm2
  number\decimal\mpdecimal\cmp_total(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2381)

  Source: [mpdecimal.c:2379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2379) · [mpdecimal.h.in:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8889ab3be814e46d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10713)

  Compare the magnitude of the operands using a total order.

  **Call shape [`mpd_cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10713):**

  ```lm2
  number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2444)

  Source: [mpdecimal.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2442) · [mpdecimal.h.in:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf962dd08bc51b90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L9315)

  **Call shape [`mpd_compare`](../../docs/core_catalog/bindings/number.lm2#L9315):**

  ```lm2
  number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-475)

  Source: [mpdecimal.h.in:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_513390e4d0eabf7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9324)

  **Call shape [`mpd_compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9324):**

  ```lm2
  number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-485)

  Source: [mpdecimal.h.in:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_940d8725ef7370e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L8782)

  Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total`](../../docs/core_catalog/bindings/number.lm2#L8782):**

  ```lm2
  number\decimal\mpdecimal\compare_total(input_result input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2433)

  Source: [mpdecimal.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2427) · [mpdecimal.h.in:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_14e96d582e165003).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8791)

  Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8791):**

  ```lm2
  number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2463)

  Source: [mpdecimal.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2457) · [mpdecimal.h.in:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e6a9e9adeb873489).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9364)

  **Call shape [`mpd_copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9364):**

  ```lm2
  number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

  Source: [mpdecimal.h.in:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586) · [mpsignal.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_143cf3cda58797c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10735)

  Canonical

  **Call shape [`mpd_iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10735):**

  ```lm2
  number\decimal\mpdecimal\iscanonical(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-265)

  Source: [mpdecimal.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L263) · [mpdecimal.h.in:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a2f12331cb3937ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10741)

  Data of decimal is const

  **Call shape [`mpd_isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10741):**

  ```lm2
  number\decimal\mpdecimal\isconst_data(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-440)

  Source: [mpdecimal.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L438) · [mpdecimal.h.in:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71ec1312554d65d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10747)

  Dynamic decimal

  **Call shape [`mpd_isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10747):**

  ```lm2
  number\decimal\mpdecimal\isdynamic(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-405)

  Source: [mpdecimal.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L403) · [mpdecimal.h.in:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e5c6e384e7409b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10753)

  Data of decimal is dynamic

  **Call shape [`mpd_isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10753):**

  ```lm2
  number\decimal\mpdecimal\isdynamic_data(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-419)

  Source: [mpdecimal.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L417) · [mpdecimal.h.in:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d73a84583b8f4765).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L10759)

  even decimal, only defined for integers

  **Call shape [`mpd_iseven`](../../docs/core_catalog/bindings/number.lm2#L10759):**

  ```lm2
  number\decimal\mpdecimal\iseven(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1042)

  Source: [mpdecimal.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1040) · [mpdecimal.h.in:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f5dd710f31057ab6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L10765)

  Finite

  **Call shape [`mpd_isfinite`](../../docs/core_catalog/bindings/number.lm2#L10765):**

  ```lm2
  number\decimal\mpdecimal\isfinite(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-273)

  Source: [mpdecimal.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L271) · [mpdecimal.h.in:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a6b415d6a11242a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10771)

  Infinite

  **Call shape [`mpd_isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10771):**

  ```lm2
  number\decimal\mpdecimal\isinfinite(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-280)

  Source: [mpdecimal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L278) · [mpdecimal.h.in:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c7b483e2e0620cda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L10777)

  Integer

  **Call shape [`mpd_isinteger`](../../docs/core_catalog/bindings/number.lm2#L10777):**

  ```lm2
  number\decimal\mpdecimal\isinteger(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-963)

  Source: [mpdecimal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L961) · [mpdecimal.h.in:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fd44a07c1065ed64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L10783)

  NaN

  **Call shape [`mpd_isnan`](../../docs/core_catalog/bindings/number.lm2#L10783):**

  ```lm2
  number\decimal\mpdecimal\isnan(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-287)

  Source: [mpdecimal.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L285) · [mpdecimal.h.in:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f9b9bcda6a9ed3b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L10789)

  Negative

  **Call shape [`mpd_isnegative`](../../docs/core_catalog/bindings/number.lm2#L10789):**

  ```lm2
  number\decimal\mpdecimal\isnegative(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-294)

  Source: [mpdecimal.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L292) · [mpdecimal.h.in:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_592e38f9dfe2d49d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L7027)

  Normal

  **Call shape [`mpd_isnormal`](../../docs/core_catalog/bindings/number.lm2#L7027):**

  ```lm2
  number\decimal\mpdecimal\isnormal(input_dec input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-350)

  Source: [mpdecimal.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L348) · [mpdecimal.h.in:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0475f1eeda7df703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L10795)

  odd decimal, only defined for integers

  **Call shape [`mpd_isodd`](../../docs/core_catalog/bindings/number.lm2#L10795):**

  ```lm2
  number\decimal\mpdecimal\isodd(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1027)

  Source: [mpdecimal.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1025) · [mpdecimal.h.in:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L711)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e615780f3b646b67).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10801)

  odd coefficient

  **Call shape [`mpd_isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10801):**

  ```lm2
  number\decimal\mpdecimal\isoddcoeff(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-377)

  Source: [mpdecimal.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L375) · [mpdecimal.h.in:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68c290204d363445).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L10565)

  odd word

  **Call shape [`mpd_isoddword`](../../docs/core_catalog/bindings/number.lm2#L10565):**

  ```lm2
  number\decimal\mpdecimal\isoddword(input_word)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-370)

  Source: [mpdecimal.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L368) · [mpdecimal.h.in:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c03cff54fa9a8e02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L10807)

  Positive

  **Call shape [`mpd_ispositive`](../../docs/core_catalog/bindings/number.lm2#L10807):**

  ```lm2
  number\decimal\mpdecimal\ispositive(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-301)

  Source: [mpdecimal.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L299) · [mpdecimal.h.in:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e041158fb91b2036).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L10813)

  qNaN

  **Call shape [`mpd_isqnan`](../../docs/core_catalog/bindings/number.lm2#L10813):**

  ```lm2
  number\decimal\mpdecimal\isqnan(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-308)

  Source: [mpdecimal.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L306) · [mpdecimal.h.in:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8f6cb5d4c8418cfc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10819)

  Data of decimal is shared

  **Call shape [`mpd_isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10819):**

  ```lm2
  number\decimal\mpdecimal\isshared_data(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-433)

  Source: [mpdecimal.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L431) · [mpdecimal.h.in:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1a75c510f43ce698).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L10825)

  Signed

  **Call shape [`mpd_issigned`](../../docs/core_catalog/bindings/number.lm2#L10825):**

  ```lm2
  number\decimal\mpdecimal\issigned(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-315)

  Source: [mpdecimal.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L313) · [mpdecimal.h.in:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_358fd1cd648c302d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L10831)

  sNaN

  **Call shape [`mpd_issnan`](../../docs/core_catalog/bindings/number.lm2#L10831):**

  ```lm2
  number\decimal\mpdecimal\issnan(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-322)

  Source: [mpdecimal.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L320) · [mpdecimal.h.in:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20e50fd967f98896).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L10837)

  Special

  **Call shape [`mpd_isspecial`](../../docs/core_catalog/bindings/number.lm2#L10837):**

  ```lm2
  number\decimal\mpdecimal\isspecial(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-329)

  Source: [mpdecimal.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L327) · [mpdecimal.h.in:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5061a32c3bfa2262).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L10843)

  Static decimal

  **Call shape [`mpd_isstatic`](../../docs/core_catalog/bindings/number.lm2#L10843):**

  ```lm2
  number\decimal\mpdecimal\isstatic(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-412)

  Source: [mpdecimal.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L410) · [mpdecimal.h.in:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc6e5530a67a0fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10849)

  Data of decimal is static

  **Call shape [`mpd_isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10849):**

  ```lm2
  number\decimal\mpdecimal\isstatic_data(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-426)

  Source: [mpdecimal.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L424) · [mpdecimal.h.in:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_262d570a2a8963ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7035)

  Subnormal

  **Call shape [`mpd_issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7035):**

  ```lm2
  number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-360)

  Source: [mpdecimal.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L358) · [mpdecimal.h.in:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e046a8b57bffed16).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L10855)

  Zero

  **Call shape [`mpd_iszero`](../../docs/core_catalog/bindings/number.lm2#L10855):**

  ```lm2
  number\decimal\mpdecimal\iszero(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-336)

  Source: [mpdecimal.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L334) · [mpdecimal.h.in:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e851652c9faba5b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10861)

  undefined for special numbers

  **Call shape [`mpd_iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10861):**

  ```lm2
  number\decimal\mpdecimal\iszerocoeff(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-343)

  Source: [mpdecimal.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L341) · [mpdecimal.h.in:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a8f774903c308497).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\max`](../../docs/core_catalog/bindings/number.lm2#L9374)

  **Call shape [`mpd_max`](../../docs/core_catalog/bindings/number.lm2#L9374):**

  ```lm2
  number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

  Source: [mpdecimal.h.in:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622) · [mpsignal.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93d79bb5ae1d6dfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L9384)

  **Call shape [`mpd_max_mag`](../../docs/core_catalog/bindings/number.lm2#L9384):**

  ```lm2
  number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

  Source: [mpdecimal.h.in:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623) · [mpsignal.c:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a91ab4677f5752cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10060)

  **Call shape [`mpd_maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10060):**

  ```lm2
  number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-126)

  Source: [mpdecimal.h.in:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1befae0ab82d0953).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L10947)

  **Call shape [`mpd_maxcontext`](../../docs/core_catalog/bindings/number.lm2#L10947):**

  ```lm2
  number\decimal\mpdecimal\maxcontext(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [context.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-86)

  Source: [mpdecimal.h.in:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2e1278f284eda99b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\min`](../../docs/core_catalog/bindings/number.lm2#L9394)

  **Call shape [`mpd_min`](../../docs/core_catalog/bindings/number.lm2#L9394):**

  ```lm2
  number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

  Source: [mpdecimal.h.in:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624) · [mpsignal.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_02d329312e25acd8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L9404)

  **Call shape [`mpd_min_mag`](../../docs/core_catalog/bindings/number.lm2#L9404):**

  ```lm2
  number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

  Source: [mpdecimal.h.in:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625) · [mpsignal.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f4a3d6c350632d60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L10985)

  Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

  **Call shape [`mpd_minalloc`](../../docs/core_catalog/bindings/number.lm2#L10985):**

  ```lm2
  number\decimal\mpdecimal\minalloc(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-572)

  Source: [mpdecimal.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L565) · [mpdecimal.h.in:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_992d33353bcc8903).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L9686)

  **Call shape [`mpd_minus`](../../docs/core_catalog/bindings/number.lm2#L9686):**

  ```lm2
  number\decimal\mpdecimal\minus(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

  Source: [mpdecimal.h.in:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626) · [mpsignal.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ee73ef4823f9361a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8548)

  quiet functions

  **Call shape [`mpd_qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8548):**

  ```lm2
  number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1622)

  Source: [mpdecimal.c:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1616) · [mpdecimal.h.in:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_670008978d38ee2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8812)

  Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

  **Call shape [`mpd_qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8812):**

  ```lm2
  number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1641)

  Source: [mpdecimal.c:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1635) · [mpdecimal.h.in:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc60070c8ec89c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L7085)

  Compare two values and return an integer result.

  **Call shape [`mpd_qcmp`](../../docs/core_catalog/bindings/number.lm2#L7085):**

  ```lm2
  number\decimal\mpdecimal\qcmp(input_a input_b input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2326)

  Source: [mpdecimal.c:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2324) · [mpdecimal.h.in:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_020356dd5cf38d5f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L8898)

  Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

  **Call shape [`mpd_qcompare`](../../docs/core_catalog/bindings/number.lm2#L8898):**

  ```lm2
  number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2344)

  Source: [mpdecimal.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2338) · [mpdecimal.h.in:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7f9ce503b5d41254).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8909)

  Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

  **Call shape [`mpd_qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8909):**

  ```lm2
  number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2362)

  Source: [mpdecimal.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2360) · [mpdecimal.h.in:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb7fa4825a621ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L8960)

  Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmax`](../../docs/core_catalog/bindings/number.lm2#L8960):**

  ```lm2
  number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:5416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416)

  Source: [mpdecimal.c:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5410) · [mpdecimal.h.in:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e3d6c3a1bd9eabb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L8973)

  Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L8973):**

  ```lm2
  number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:5452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452)

  Source: [mpdecimal.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5447) · [mpdecimal.h.in:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cb14819fcddb332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7891)

  Set the coefficient to all nines.

  **Call shape [`mpd_qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7891):**

  ```lm2
  number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-786)

  Source: [mpdecimal.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L784) · [mpdecimal.h.in:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93920f6cab7b1740).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L8987)

  Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmin`](../../docs/core_catalog/bindings/number.lm2#L8987):**

  ```lm2
  number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489)

  Source: [mpdecimal.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5483) · [mpdecimal.h.in:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8a9ca3aa9ce56c3e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9000)

  Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9000):**

  ```lm2
  number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525)

  Source: [mpdecimal.c:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5520) · [mpdecimal.h.in:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2a60ea2ddc2db9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L8673)

  Like the minus operator.

  **Call shape [`mpd_qminus`](../../docs/core_catalog/bindings/number.lm2#L8673):**

  ```lm2
  number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244)

  Source: [mpdecimal.c:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6242) · [mpdecimal.h.in:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ef03962884862062).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10719)

  **Call shape [`mpd_same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10719):**

  ```lm2
  number\decimal\mpdecimal\same_quantum(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7536)

  Source: [mpdecimal.h.in:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efadacc0e1ed6a0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L10897)

  0 if dec is positive, 1 if dec is negative

  **Call shape [`mpd_sign`](../../docs/core_catalog/bindings/number.lm2#L10897):**

  ```lm2
  number\decimal\mpdecimal\sign(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-384)

  Source: [mpdecimal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L382) · [mpdecimal.h.in:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d34a5e3ddeed4266).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L7922)

  copy sign from another decimal

  **Call shape [`mpd_signcpy`](../../docs/core_catalog/bindings/number.lm2#L7922):**

  ```lm2
  number\decimal\mpdecimal\signcpy(input_result input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-632)

  Source: [mpdecimal.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L630) · [mpdecimal.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6b30829bfd70e2c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6192)

  Non-computational

  **Call shape [`decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6192):**

  ```lm2
  number\decimal\decnumber\decQuadClass(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decQuad.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L149) · [decQuad.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7c6b18ee2f4851bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5497)

  Comparisons

  **Call shape [`decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5497):**

  ```lm2
  number\decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decQuad.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L136) · [decQuad.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bfa83fae26e60a31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5505)

  **Call shape [`decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5505):**

  ```lm2
  number\decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decQuad.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L138) · [decBasic.c:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a6707d8706aa3ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5432)

  **Call shape [`decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5432):**

  ```lm2
  number\decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decQuad.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L139) · [decBasic.c:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_53fcd9b15eaddb46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5439)

  **Call shape [`decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5439):**

  ```lm2
  number\decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decQuad.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L140) · [decBasic.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5171d1b1856921dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5446)

  **Call shape [`decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5446):**

  ```lm2
  number\decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decQuad.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L147) · [decBasic.c:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15f94310d8d06b44).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6215)

  **Call shape [`decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6215):**

  ```lm2
  number\decimal\decnumber\decQuadIsCanonical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decQuad.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L153) · [decBasic.c:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19c15d4329b203dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6220)

  **Call shape [`decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6220):**

  ```lm2
  number\decimal\decnumber\decQuadIsFinite(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decQuad.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L154) · [decBasic.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9b6a6db9be4c643b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6225)

  **Call shape [`decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6225):**

  ```lm2
  number\decimal\decnumber\decQuadIsInfinite(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decQuad.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L157) · [decBasic.c:2412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_374ed0348890e16a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6230)

  **Call shape [`decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6230):**

  ```lm2
  number\decimal\decnumber\decQuadIsInteger(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decQuad.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L155) · [decBasic.c:2415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2b75e21bd76bca36).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6235)

  **Call shape [`decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6235):**

  ```lm2
  number\decimal\decnumber\decQuadIsLogical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decQuad.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L156) · [decBasic.c:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9aa9d19ac65da2bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6240)

  **Call shape [`decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6240):**

  ```lm2
  number\decimal\decnumber\decQuadIsNaN(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decQuad.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L158) · [decBasic.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0a5680cbcf8b3601).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6245)

  **Call shape [`decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6245):**

  ```lm2
  number\decimal\decnumber\decQuadIsNegative(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decQuad.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L159) · [decBasic.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c0cd1e990ad4996c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6250)

  **Call shape [`decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6250):**

  ```lm2
  number\decimal\decnumber\decQuadIsNormal(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decQuad.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L160) · [decBasic.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_545ff471fdaa6145).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6255)

  **Call shape [`decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6255):**

  ```lm2
  number\decimal\decnumber\decQuadIsPositive(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decQuad.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L161) · [decBasic.c:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e619483da43eae93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6260)

  **Call shape [`decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6260):**

  ```lm2
  number\decimal\decnumber\decQuadIsSignaling(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decQuad.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L162) · [decBasic.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7f62b4e285bd603f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6265)

  **Call shape [`decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6265):**

  ```lm2
  number\decimal\decnumber\decQuadIsSignalling(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decQuad.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L163) · [decBasic.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b2e8103fca5dfb4a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6270)

  **Call shape [`decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6270):**

  ```lm2
  number\decimal\decnumber\decQuadIsSigned(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decQuad.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L164) · [decBasic.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_478e792455e47f00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6275)

  **Call shape [`decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6275):**

  ```lm2
  number\decimal\decnumber\decQuadIsSubnormal(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decQuad.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L165) · [decBasic.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_46b4d449801064a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6280)

  **Call shape [`decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6280):**

  ```lm2
  number\decimal\decnumber\decQuadIsZero(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decQuad.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L166) · [decBasic.c:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_482b7ae5b6eb98b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5529)

  **Call shape [`decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5529):**

  ```lm2
  number\decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decQuad.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L113) · [decBasic.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d9f1bf633cf763ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5537)

  **Call shape [`decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5537):**

  ```lm2
  number\decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decQuad.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L114) · [decBasic.c:2543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f87f10d2dd7114db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5545)

  **Call shape [`decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5545):**

  ```lm2
  number\decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decQuad.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L115) · [decBasic.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_06fe49c682046e35).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5553)

  **Call shape [`decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5553):**

  ```lm2
  number\decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decQuad.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L116) · [decBasic.c:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4da224abc3359f56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5677)

  **Call shape [`decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5677):**

  ```lm2
  number\decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decQuad.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L117) · [decBasic.c:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_18fe58ef3ee48548).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6173)

  **Call shape [`decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6173):**

  ```lm2
  number\decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decQuad.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L168) · [decBasic.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7cb9e2645af1a6b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6316)

  Format-dependent utilities

  **Call shape [`decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6316):**

  ```lm2
  number\decimal\decnumber\decimal128IsCanonical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decimal128.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-473)

  Source: [decimal128.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L77) · [decimal128.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_adc44cfb9b739ddd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect.

- [`number\decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6327)

  Format-dependent utilities

  **Call shape [`decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6327):**

  ```lm2
  number\decimal\decnumber\decimal32IsCanonical(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decimal32.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-400)

  Source: [decimal32.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L77) · [decimal32.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a5b88abb3794986).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
