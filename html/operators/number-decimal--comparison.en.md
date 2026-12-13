# Comparison and number classification

Comparison and number classification — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Numerical comparison, classification and total ordering of representations answer different questions. Operations account for special values including NaNs and infinities; total-order variants also order those representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3674) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6937) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L6170)

  Non-computational

  **Call shape [`decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L6170):**

  ```lm2
  number\decimal\decnumber\decDoubleClass(input_arg1)
  ```

  <a id="worked-capi_ac31d07fe619328e"></a>
  **LMX example · `decDoubleClass`**

  Collect the inputs of `decDoubleClass` in one method description.

  ```lm2
  ReadDecDoubleClass:
      const: @number\decimal\decnumber\decDouble: inputDecDouble1
      return: number\decimal\decnumber\enum_decClass
      run:
          return: number\decimal\decnumber\decDoubleClass(inputDecDouble1)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decDouble.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-127) · [LMX adapter: number.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6164) · [decDouble.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-128) · [LMX adapter: number.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6164)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac31d07fe619328e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4625)

  Comparisons

  **Call shape [`decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4625):**

  ```lm2
  number\decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decDouble.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-114) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decDouble.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-115) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e80856618a2dc53b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4633)

  **Call shape [`decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4633):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decDouble.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-116) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e4a024fb58323a1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4559)

  **Call shape [`decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4559):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decDouble.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-117) · [LMX adapter: number.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df373fc79bf7b89b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4566)

  **Call shape [`decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4566):**

  ```lm2
  number\decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decDouble.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-118) · [LMX adapter: number.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_43585de139fb4697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4573)

  **Call shape [`decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4573):**

  ```lm2
  number\decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decDouble.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-125) · [LMX adapter: number.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0506323f97833766).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6193)

  **Call shape [`decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6193):**

  ```lm2
  number\decimal\decnumber\decDoubleIsCanonical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decDouble.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-131) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4a7f56397e24ee6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6198)

  **Call shape [`decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6198):**

  ```lm2
  number\decimal\decnumber\decDoubleIsFinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decDouble.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-132) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_398a2b6688534158).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6203)

  **Call shape [`decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6203):**

  ```lm2
  number\decimal\decnumber\decDoubleIsInfinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decDouble.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-133) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1ca5b3ed73203a21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6208)

  **Call shape [`decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6208):**

  ```lm2
  number\decimal\decnumber\decDoubleIsInteger(input_arg1)
  ```

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decDouble.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-134) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5cc161ad10837f8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6214)

  **Call shape [`decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6214):**

  ```lm2
  number\decimal\decnumber\decDoubleIsLogical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decDouble.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-135) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12a28dbd936a32bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6219)

  **Call shape [`decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6219):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNaN(input_arg1)
  ```

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decDouble.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-136) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_44a72f80968ce10c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6224)

  **Call shape [`decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6224):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNegative(input_arg1)
  ```

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decDouble.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-137) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_daa6dc5e7999144d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6229)

  **Call shape [`decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6229):**

  ```lm2
  number\decimal\decnumber\decDoubleIsNormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decDouble.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-138) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cc33c931d917a987).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6234)

  **Call shape [`decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6234):**

  ```lm2
  number\decimal\decnumber\decDoubleIsPositive(input_arg1)
  ```

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decDouble.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-139) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a56cc3076209d46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6239)

  **Call shape [`decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6239):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSignaling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decDouble.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-140) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8eaa789ff815b49e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6244)

  **Call shape [`decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6244):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSignalling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decDouble.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-141) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc4730646dcaa3da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6249)

  **Call shape [`decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6249):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSigned(input_arg1)
  ```

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decDouble.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-142) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df97131449046316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6254)

  **Call shape [`decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6254):**

  ```lm2
  number\decimal\decnumber\decDoubleIsSubnormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decDouble.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-143) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7d1b531edc0266d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6259)

  **Call shape [`decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6259):**

  ```lm2
  number\decimal\decnumber\decDoubleIsZero(input_arg1)
  ```

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decDouble.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-144) · [LMX adapter: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7546796e9f90586a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4657)

  **Call shape [`decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4657):**

  ```lm2
  number\decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decDouble.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-91) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2ce065a21db61d3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4665)

  **Call shape [`decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4665):**

  ```lm2
  number\decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decDouble.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-92) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fa1213c6f40e529e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4673)

  **Call shape [`decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4673):**

  ```lm2
  number\decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decDouble.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-93) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_10439ad64401696e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4681)

  **Call shape [`decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4681):**

  ```lm2
  number\decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decDouble.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-94) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b6bfe87e5664498).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4808)

  **Call shape [`decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4808):**

  ```lm2
  number\decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decDouble.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-95) · [LMX adapter: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b6b96432816e3d0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6151)

  **Call shape [`decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6151):**

  ```lm2
  number\decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decDouble.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-146) · [LMX adapter: number.lm2:6144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6144) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_de9c8b8a5f57a236).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6442)

  Format-dependent utilities

  **Call shape [`decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6442):**

  ```lm2
  number\decimal\decnumber\decimal64IsCanonical(input_arg1)
  ```

  **C implementation:** [decimal64.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-462)

  Source: [decimal64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-79) · [LMX adapter: number.lm2:6436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6436) · [decimal64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-80) · [LMX adapter: number.lm2:6436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6436)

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

- [`number\decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3981)

  Utilities

  **Call shape [`decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3981):**

  ```lm2
  number\decimal\decnumber\decNumberClass(input_arg1 input_arg2)
  ```

  <a id="worked-capi_975d5892d3a7c2ba"></a>
  **LMX example · `decNumberClass`**

  Collect the inputs of `decNumberClass` in one method description.

  ```lm2
  ReadDecNumberClass:
      const: @number\decimal\decnumber\decNumber: inputDecNumber1
      @number\decimal\decnumber\decContext: inputDecContext2
      return: number\decimal\decnumber\enum_decClass
      run:
          return: number\decimal\decnumber\decNumberClass(inputDecNumber1 inputDecContext2)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decNumber.c:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3297)

  Source: [decNumber.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-150) · [LMX adapter: number.lm2:3973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3973) · [decNumber.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-151) · [LMX adapter: number.lm2:3973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_975d5892d3a7c2ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L5042)

  **Call shape [`decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L5042):**

  ```lm2
  number\decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-853)

  Source: [decNumber.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-113) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_48a8fb30259da612).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5050)

  **Call shape [`decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5050):**

  ```lm2
  number\decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-873)

  Source: [decNumber.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-114) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dcc5568685397e91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5059)

  **Call shape [`decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5059):**

  ```lm2
  number\decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-894)

  Source: [decNumber.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-115) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9d9d1561aa80c83d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5068)

  **Call shape [`decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5068):**

  ```lm2
  number\decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-915)

  Source: [decNumber.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-116) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-907)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_295b071c8af3b68f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4983)

  **Call shape [`decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4983):**

  ```lm2
  number\decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3432)

  Source: [decNumber.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-156) · [LMX adapter: number.lm2:4974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4974) · [decNumber.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_240244022eaff9d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3993)

  Functions for testing decNumbers (normality depends on context)

  **Call shape [`decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3993):**

  ```lm2
  number\decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3514)

  Source: [decNumber.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-164) · [LMX adapter: number.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-165) · [LMX adapter: number.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_406b3dd40005bc77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3999)

  **Call shape [`decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3999):**

  ```lm2
  number\decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3534)

  Source: [decNumber.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-166) · [LMX adapter: number.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_64b5c74b6749fbcd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L5094)

  **Call shape [`decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L5094):**

  ```lm2
  number\decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1532)

  Source: [decNumber.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-125) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_99f1effb978a4964).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5103)

  **Call shape [`decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5103):**

  ```lm2
  number\decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1555)

  Source: [decNumber.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-126) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f3d8c1a3fb1c5518).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L5112)

  **Call shape [`decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L5112):**

  ```lm2
  number\decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1578)

  Source: [decNumber.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-127) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_064f0f7cdf65754d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L5121)

  **Call shape [`decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L5121):**

  ```lm2
  number\decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1601)

  Source: [decNumber.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-128) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b36e0c0f89b2ffe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5307)

  **Call shape [`decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5307):**

  ```lm2
  number\decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1626)

  Source: [decNumber.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-129) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e1df28337a7e007f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4990)

  **Call shape [`decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4990):**

  ```lm2
  number\decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2571)

  Source: [decNumber.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-141) · [LMX adapter: number.lm2:4974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4974) · [decNumber.c:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e19b2e669755bdc0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L9726)

  **Call shape [`mpd_check_nan`](../../docs/core_catalog/bindings/number.lm2#L9726):**

  ```lm2
  number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-96)

  Source: [mpdecimal.h.in:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-556) · [LMX adapter: number.lm2:9714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9714) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9714)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fc7cb7e461644a1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L9466)

  **Call shape [`mpd_check_nans`](../../docs/core_catalog/bindings/number.lm2#L9466):**

  ```lm2
  number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-107)

  Source: [mpdecimal.h.in:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-557) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_238596d59f321874).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\class`](../../docs/core_catalog/bindings/number.lm2#L7085)

  Class of an operand. Returns a pointer to the constant name.

  **Call shape [`mpd_class`](../../docs/core_catalog/bindings/number.lm2#L7085):**

  ```lm2
  number\decimal\mpdecimal\class(input_a input_ctx)
  ```

  **C implementation:** [mpdecimal.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2770)

  Source: [mpdecimal.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2768) · [mpdecimal.h.in:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-436) · [LMX adapter: number.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_210e99190114787b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L7147)

  **Call shape [`mpd_cmp`](../../docs/core_catalog/bindings/number.lm2#L7147):**

  ```lm2
  number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-465)

  Source: [mpdecimal.h.in:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-598) · [LMX adapter: number.lm2:7135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7135) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f8f815a30849e2a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10911)

  Compare the operands using a total order.

  **Call shape [`mpd_cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10911):**

  ```lm2
  number\decimal\mpdecimal\cmp_total(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2381)

  Source: [mpdecimal.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2379) · [mpdecimal.h.in:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-463) · [LMX adapter: number.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8889ab3be814e46d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10920)

  Compare the magnitude of the operands using a total order.

  **Call shape [`mpd_cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10920):**

  ```lm2
  number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2444)

  Source: [mpdecimal.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2442) · [mpdecimal.h.in:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-464) · [LMX adapter: number.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf962dd08bc51b90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L9478)

  **Call shape [`mpd_compare`](../../docs/core_catalog/bindings/number.lm2#L9478):**

  ```lm2
  number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-475)

  Source: [mpdecimal.h.in:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-599) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_513390e4d0eabf7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9490)

  **Call shape [`mpd_compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9490):**

  ```lm2
  number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-485)

  Source: [mpdecimal.h.in:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-600) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_940d8725ef7370e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L8924)

  Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total`](../../docs/core_catalog/bindings/number.lm2#L8924):**

  ```lm2
  number\decimal\mpdecimal\compare_total(input_result input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2433)

  Source: [mpdecimal.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2427) · [mpdecimal.h.in:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-465) · [LMX adapter: number.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_14e96d582e165003).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8936)

  Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8936):**

  ```lm2
  number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2463)

  Source: [mpdecimal.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2457) · [mpdecimal.h.in:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-466) · [LMX adapter: number.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e6a9e9adeb873489).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9530)

  **Call shape [`mpd_copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9530):**

  ```lm2
  number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

  Source: [mpdecimal.h.in:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-586) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_143cf3cda58797c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10946)

  Canonical

  **Call shape [`mpd_iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10946):**

  ```lm2
  number\decimal\mpdecimal\iscanonical(input_dec)
  ```

  **C implementation:** [mpdecimal.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-265)

  Source: [mpdecimal.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-263) · [mpdecimal.h.in:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-691) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a2f12331cb3937ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10953)

  Data of decimal is const

  **Call shape [`mpd_isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10953):**

  ```lm2
  number\decimal\mpdecimal\isconst_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-440)

  Source: [mpdecimal.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-438) · [mpdecimal.h.in:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-725) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71ec1312554d65d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10960)

  Dynamic decimal

  **Call shape [`mpd_isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10960):**

  ```lm2
  number\decimal\mpdecimal\isdynamic(input_dec)
  ```

  **C implementation:** [mpdecimal.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-405)

  Source: [mpdecimal.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-403) · [mpdecimal.h.in:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-720) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e5c6e384e7409b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10967)

  Data of decimal is dynamic

  **Call shape [`mpd_isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10967):**

  ```lm2
  number\decimal\mpdecimal\isdynamic_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-419)

  Source: [mpdecimal.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-417) · [mpdecimal.h.in:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-722) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d73a84583b8f4765).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L10974)

  even decimal, only defined for integers

  **Call shape [`mpd_iseven`](../../docs/core_catalog/bindings/number.lm2#L10974):**

  ```lm2
  number\decimal\mpdecimal\iseven(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Even: Undefined for non-integers!

  </details>

  **C implementation:** [mpdecimal.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1042)

  Source: [mpdecimal.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1040) · [mpdecimal.h.in:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-713) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f5dd710f31057ab6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L10981)

  Finite

  **Call shape [`mpd_isfinite`](../../docs/core_catalog/bindings/number.lm2#L10981):**

  ```lm2
  number\decimal\mpdecimal\isfinite(input_dec)
  ```

  **C implementation:** [mpdecimal.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-273)

  Source: [mpdecimal.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-271) · [mpdecimal.h.in:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-692) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a6b415d6a11242a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10988)

  Infinite

  **Call shape [`mpd_isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10988):**

  ```lm2
  number\decimal\mpdecimal\isinfinite(input_dec)
  ```

  **C implementation:** [mpdecimal.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-280)

  Source: [mpdecimal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-278) · [mpdecimal.h.in:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-693) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c7b483e2e0620cda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L10995)

  Integer

  **Call shape [`mpd_isinteger`](../../docs/core_catalog/bindings/number.lm2#L10995):**

  ```lm2
  number\decimal\mpdecimal\isinteger(input_dec)
  ```

  **C implementation:** [mpdecimal.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-963)

  Source: [mpdecimal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-961) · [mpdecimal.h.in:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-694) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fd44a07c1065ed64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L11002)

  NaN

  **Call shape [`mpd_isnan`](../../docs/core_catalog/bindings/number.lm2#L11002):**

  ```lm2
  number\decimal\mpdecimal\isnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-287)

  Source: [mpdecimal.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-285) · [mpdecimal.h.in:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-695) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f9b9bcda6a9ed3b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L11009)

  Negative

  **Call shape [`mpd_isnegative`](../../docs/core_catalog/bindings/number.lm2#L11009):**

  ```lm2
  number\decimal\mpdecimal\isnegative(input_dec)
  ```

  **C implementation:** [mpdecimal.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-294)

  Source: [mpdecimal.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-292) · [mpdecimal.h.in:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-696) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_592e38f9dfe2d49d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L7099)

  Normal

  **Call shape [`mpd_isnormal`](../../docs/core_catalog/bindings/number.lm2#L7099):**

  ```lm2
  number\decimal\mpdecimal\isnormal(input_dec input_ctx)
  ```

  **C implementation:** [mpdecimal.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-350)

  Source: [mpdecimal.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-348) · [mpdecimal.h.in:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-705) · [LMX adapter: number.lm2:7089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0475f1eeda7df703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L11016)

  odd decimal, only defined for integers

  **Call shape [`mpd_isodd`](../../docs/core_catalog/bindings/number.lm2#L11016):**

  ```lm2
  number\decimal\mpdecimal\isodd(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd decimal: Undefined for non-integers!

  </details>

  **C implementation:** [mpdecimal.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1027)

  Source: [mpdecimal.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1025) · [mpdecimal.h.in:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-711) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e615780f3b646b67).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L11023)

  odd coefficient

  **Call shape [`mpd_isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L11023):**

  ```lm2
  number\decimal\mpdecimal\isoddcoeff(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd coefficient

  </details>

  **C implementation:** [mpdecimal.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-377)

  Source: [mpdecimal.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-375) · [mpdecimal.h.in:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-709) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68c290204d363445).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L10765)

  odd word

  **Call shape [`mpd_isoddword`](../../docs/core_catalog/bindings/number.lm2#L10765):**

  ```lm2
  number\decimal\mpdecimal\isoddword(input_word)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd word

  </details>

  **C implementation:** [mpdecimal.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-370)

  Source: [mpdecimal.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-368) · [mpdecimal.h.in:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-707) · [LMX adapter: number.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10758)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c03cff54fa9a8e02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L11030)

  Positive

  **Call shape [`mpd_ispositive`](../../docs/core_catalog/bindings/number.lm2#L11030):**

  ```lm2
  number\decimal\mpdecimal\ispositive(input_dec)
  ```

  **C implementation:** [mpdecimal.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-301)

  Source: [mpdecimal.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-299) · [mpdecimal.h.in:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-697) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e041158fb91b2036).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L11037)

  qNaN

  **Call shape [`mpd_isqnan`](../../docs/core_catalog/bindings/number.lm2#L11037):**

  ```lm2
  number\decimal\mpdecimal\isqnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-308)

  Source: [mpdecimal.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-306) · [mpdecimal.h.in:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-698) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8f6cb5d4c8418cfc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L11044)

  Data of decimal is shared

  **Call shape [`mpd_isshared_data`](../../docs/core_catalog/bindings/number.lm2#L11044):**

  ```lm2
  number\decimal\mpdecimal\isshared_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-433)

  Source: [mpdecimal.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-431) · [mpdecimal.h.in:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-724) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1a75c510f43ce698).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L11051)

  Signed

  **Call shape [`mpd_issigned`](../../docs/core_catalog/bindings/number.lm2#L11051):**

  ```lm2
  number\decimal\mpdecimal\issigned(input_dec)
  ```

  **C implementation:** [mpdecimal.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-315)

  Source: [mpdecimal.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-313) · [mpdecimal.h.in:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-699) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_358fd1cd648c302d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L11058)

  sNaN

  **Call shape [`mpd_issnan`](../../docs/core_catalog/bindings/number.lm2#L11058):**

  ```lm2
  number\decimal\mpdecimal\issnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-322)

  Source: [mpdecimal.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-320) · [mpdecimal.h.in:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-700) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20e50fd967f98896).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L11065)

  Special

  **Call shape [`mpd_isspecial`](../../docs/core_catalog/bindings/number.lm2#L11065):**

  ```lm2
  number\decimal\mpdecimal\isspecial(input_dec)
  ```

  **C implementation:** [mpdecimal.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-329)

  Source: [mpdecimal.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-327) · [mpdecimal.h.in:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-701) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5061a32c3bfa2262).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L11072)

  Static decimal

  **Call shape [`mpd_isstatic`](../../docs/core_catalog/bindings/number.lm2#L11072):**

  ```lm2
  number\decimal\mpdecimal\isstatic(input_dec)
  ```

  **C implementation:** [mpdecimal.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-412)

  Source: [mpdecimal.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-410) · [mpdecimal.h.in:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-721) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc6e5530a67a0fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L11079)

  Data of decimal is static

  **Call shape [`mpd_isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L11079):**

  ```lm2
  number\decimal\mpdecimal\isstatic_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-426)

  Source: [mpdecimal.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-424) · [mpdecimal.h.in:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-723) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_262d570a2a8963ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7108)

  Subnormal

  **Call shape [`mpd_issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7108):**

  ```lm2
  number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
  ```

  **C implementation:** [mpdecimal.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-360)

  Source: [mpdecimal.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-358) · [mpdecimal.h.in:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-706) · [LMX adapter: number.lm2:7089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e046a8b57bffed16).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L11086)

  Zero

  **Call shape [`mpd_iszero`](../../docs/core_catalog/bindings/number.lm2#L11086):**

  ```lm2
  number\decimal\mpdecimal\iszero(input_dec)
  ```

  **C implementation:** [mpdecimal.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-336)

  Source: [mpdecimal.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-334) · [mpdecimal.h.in:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-702) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e851652c9faba5b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11093)

  undefined for special numbers

  **Call shape [`mpd_iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11093):**

  ```lm2
  number\decimal\mpdecimal\iszerocoeff(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Test for zero when specials have been ruled out already

  </details>

  **C implementation:** [mpdecimal.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-343)

  Source: [mpdecimal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-341) · [mpdecimal.h.in:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-703) · [LMX adapter: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a8f774903c308497).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\max`](../../docs/core_catalog/bindings/number.lm2#L9540)

  **Call shape [`mpd_max`](../../docs/core_catalog/bindings/number.lm2#L9540):**

  ```lm2
  number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

  Source: [mpdecimal.h.in:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-622) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93d79bb5ae1d6dfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L9550)

  **Call shape [`mpd_max_mag`](../../docs/core_catalog/bindings/number.lm2#L9550):**

  ```lm2
  number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

  Source: [mpdecimal.h.in:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-623) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a91ab4677f5752cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10237)

  **Call shape [`mpd_maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10237):**

  ```lm2
  number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
  ```

  **C implementation:** [mpsignal.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-126)

  Source: [mpdecimal.h.in:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-559) · [LMX adapter: number.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10221) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1befae0ab82d0953).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11184)

  **Call shape [`mpd_maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11184):**

  ```lm2
  number\decimal\mpdecimal\maxcontext(input_ctx)
  ```

  **C implementation:** [context.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-86)

  Source: [mpdecimal.h.in:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-271) · [LMX adapter: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11167) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2e1278f284eda99b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\min`](../../docs/core_catalog/bindings/number.lm2#L9560)

  **Call shape [`mpd_min`](../../docs/core_catalog/bindings/number.lm2#L9560):**

  ```lm2
  number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

  Source: [mpdecimal.h.in:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-624) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_02d329312e25acd8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L9570)

  **Call shape [`mpd_min_mag`](../../docs/core_catalog/bindings/number.lm2#L9570):**

  ```lm2
  number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

  Source: [mpdecimal.h.in:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-625) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f4a3d6c350632d60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L11225)

  Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

  **Call shape [`mpd_minalloc`](../../docs/core_catalog/bindings/number.lm2#L11225):**

  ```lm2
  number\decimal\mpdecimal\minalloc(input_result)
  ```

  **C implementation:** [mpdecimal.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-572)

  Source: [mpdecimal.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-565) · [mpdecimal.h.in:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-793) · [LMX adapter: number.lm2:11210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_992d33353bcc8903).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L9859)

  **Call shape [`mpd_minus`](../../docs/core_catalog/bindings/number.lm2#L9859):**

  ```lm2
  number\decimal\mpdecimal\minus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

  Source: [mpdecimal.h.in:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-626) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ee73ef4823f9361a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8687)

  quiet functions

  **Call shape [`mpd_qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8687):**

  ```lm2
  number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check if the operand is NaN, copy to result and return 1 if this is
  the case. Copying can fail since NaNs are allowed to have a payload that
  does not fit in MPD_MINALLOC.

  </details>

  **C implementation:** [mpdecimal.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1622)

  Source: [mpdecimal.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1616) · [mpdecimal.h.in:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-431) · [LMX adapter: number.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8671)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_670008978d38ee2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8961)

  Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

  **Call shape [`mpd_qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8961):**

  ```lm2
  number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1641)

  Source: [mpdecimal.c:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1635) · [mpdecimal.h.in:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-433) · [LMX adapter: number.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8941)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc60070c8ec89c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L7165)

  Compare two values and return an integer result.

  **Call shape [`mpd_qcmp`](../../docs/core_catalog/bindings/number.lm2#L7165):**

  ```lm2
  number\decimal\mpdecimal\qcmp(input_a input_b input_status)
  ```

  **C implementation:** [mpdecimal.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2326)

  Source: [mpdecimal.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2324) · [mpdecimal.h.in:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-460) · [LMX adapter: number.lm2:7152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_020356dd5cf38d5f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L9051)

  Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

  **Call shape [`mpd_qcompare`](../../docs/core_catalog/bindings/number.lm2#L9051):**

  ```lm2
  number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2344)

  Source: [mpdecimal.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2338) · [mpdecimal.h.in:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-461) · [LMX adapter: number.lm2:9031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7f9ce503b5d41254).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L9066)

  Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

  **Call shape [`mpd_qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L9066):**

  ```lm2
  number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2362)

  Source: [mpdecimal.c:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2360) · [mpdecimal.h.in:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-462) · [LMX adapter: number.lm2:9031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb7fa4825a621ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L9117)

  Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmax`](../../docs/core_catalog/bindings/number.lm2#L9117):**

  ```lm2
  number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416)

  Source: [mpdecimal.c:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5410) · [mpdecimal.h.in:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-475) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e3d6c3a1bd9eabb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9130)

  Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9130):**

  ```lm2
  number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452)

  Source: [mpdecimal.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5447) · [mpdecimal.h.in:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-476) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cb14819fcddb332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L8006)

  Set the coefficient to all nines.

  **Call shape [`mpd_qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L8006):**

  ```lm2
  number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-786)

  Source: [mpdecimal.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-784) · [mpdecimal.h.in:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-399) · [LMX adapter: number.lm2:7983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7983)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93920f6cab7b1740).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L9144)

  Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmin`](../../docs/core_catalog/bindings/number.lm2#L9144):**

  ```lm2
  number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489)

  Source: [mpdecimal.c:5483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5483) · [mpdecimal.h.in:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-477) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8a9ca3aa9ce56c3e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9157)

  Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9157):**

  ```lm2
  number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525)

  Source: [mpdecimal.c:5520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5520) · [mpdecimal.h.in:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-478) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2a60ea2ddc2db9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L8812)

  Like the minus operator.

  **Call shape [`mpd_qminus`](../../docs/core_catalog/bindings/number.lm2#L8812):**

  ```lm2
  number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244)

  Source: [mpdecimal.c:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6242) · [mpdecimal.h.in:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-479) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ef03962884862062).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10928)

  **Call shape [`mpd_same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10928):**

  ```lm2
  number\decimal\mpdecimal\same_quantum(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7536)

  Source: [mpdecimal.h.in:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-451) · [LMX adapter: number.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10901) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efadacc0e1ed6a0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L11133)

  0 if dec is positive, 1 if dec is negative

  **Call shape [`mpd_sign`](../../docs/core_catalog/bindings/number.lm2#L11133):**

  ```lm2
  number\decimal\mpdecimal\sign(input_dec)
  ```

  **C implementation:** [mpdecimal.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-384)

  Source: [mpdecimal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-382) · [mpdecimal.h.in:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-715) · [LMX adapter: number.lm2:11126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d34a5e3ddeed4266).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L8043)

  copy sign from another decimal

  **Call shape [`mpd_signcpy`](../../docs/core_catalog/bindings/number.lm2#L8043):**

  ```lm2
  number\decimal\mpdecimal\signcpy(input_result input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy sign from another decimal

  </details>

  **C implementation:** [mpdecimal.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-632)

  Source: [mpdecimal.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-630) · [mpdecimal.h.in:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-736) · [LMX adapter: number.lm2:8025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6b30829bfd70e2c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6295)

  Non-computational

  **Call shape [`decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6295):**

  ```lm2
  number\decimal\decnumber\decQuadClass(input_arg1)
  ```

  <a id="worked-capi_7c6b18ee2f4851bf"></a>
  **LMX example · `decQuadClass`**

  Collect the inputs of `decQuadClass` in one method description.

  ```lm2
  ReadDecQuadClass:
      const: @number\decimal\decnumber\decQuad: inputDecQuad1
      return: number\decimal\decnumber\enum_decClass
      run:
          return: number\decimal\decnumber\decQuadClass(inputDecQuad1)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decQuad.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-149) · [LMX adapter: number.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289) · [decQuad.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-150) · [LMX adapter: number.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7c6b18ee2f4851bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5584)

  Comparisons

  **Call shape [`decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5584):**

  ```lm2
  number\decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decQuad.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-136) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decQuad.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-137) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bfa83fae26e60a31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5592)

  **Call shape [`decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5592):**

  ```lm2
  number\decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decQuad.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-138) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a6707d8706aa3ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5518)

  **Call shape [`decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5518):**

  ```lm2
  number\decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decQuad.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-139) · [LMX adapter: number.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_53fcd9b15eaddb46).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5525)

  **Call shape [`decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5525):**

  ```lm2
  number\decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decQuad.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-140) · [LMX adapter: number.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5171d1b1856921dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5532)

  **Call shape [`decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5532):**

  ```lm2
  number\decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decQuad.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-147) · [LMX adapter: number.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15f94310d8d06b44).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6318)

  **Call shape [`decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6318):**

  ```lm2
  number\decimal\decnumber\decQuadIsCanonical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decQuad.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-153) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19c15d4329b203dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6323)

  **Call shape [`decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6323):**

  ```lm2
  number\decimal\decnumber\decQuadIsFinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decQuad.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-154) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9b6a6db9be4c643b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6328)

  **Call shape [`decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6328):**

  ```lm2
  number\decimal\decnumber\decQuadIsInfinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decQuad.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-157) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_374ed0348890e16a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6333)

  **Call shape [`decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6333):**

  ```lm2
  number\decimal\decnumber\decQuadIsInteger(input_arg1)
  ```

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decQuad.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-155) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2b75e21bd76bca36).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6339)

  **Call shape [`decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6339):**

  ```lm2
  number\decimal\decnumber\decQuadIsLogical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decQuad.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-156) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9aa9d19ac65da2bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6344)

  **Call shape [`decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6344):**

  ```lm2
  number\decimal\decnumber\decQuadIsNaN(input_arg1)
  ```

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decQuad.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-158) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0a5680cbcf8b3601).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6349)

  **Call shape [`decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6349):**

  ```lm2
  number\decimal\decnumber\decQuadIsNegative(input_arg1)
  ```

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decQuad.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-159) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c0cd1e990ad4996c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6354)

  **Call shape [`decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6354):**

  ```lm2
  number\decimal\decnumber\decQuadIsNormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decQuad.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-160) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_545ff471fdaa6145).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6359)

  **Call shape [`decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6359):**

  ```lm2
  number\decimal\decnumber\decQuadIsPositive(input_arg1)
  ```

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decQuad.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-161) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e619483da43eae93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6364)

  **Call shape [`decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6364):**

  ```lm2
  number\decimal\decnumber\decQuadIsSignaling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decQuad.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-162) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7f62b4e285bd603f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6369)

  **Call shape [`decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6369):**

  ```lm2
  number\decimal\decnumber\decQuadIsSignalling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decQuad.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-163) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b2e8103fca5dfb4a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6374)

  **Call shape [`decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6374):**

  ```lm2
  number\decimal\decnumber\decQuadIsSigned(input_arg1)
  ```

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decQuad.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-164) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_478e792455e47f00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6379)

  **Call shape [`decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6379):**

  ```lm2
  number\decimal\decnumber\decQuadIsSubnormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decQuad.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-165) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_46b4d449801064a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6384)

  **Call shape [`decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6384):**

  ```lm2
  number\decimal\decnumber\decQuadIsZero(input_arg1)
  ```

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decQuad.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-166) · [LMX adapter: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_482b7ae5b6eb98b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5616)

  **Call shape [`decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5616):**

  ```lm2
  number\decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decQuad.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-113) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d9f1bf633cf763ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5624)

  **Call shape [`decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5624):**

  ```lm2
  number\decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decQuad.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-114) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f87f10d2dd7114db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5632)

  **Call shape [`decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5632):**

  ```lm2
  number\decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decQuad.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-115) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_06fe49c682046e35).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5640)

  **Call shape [`decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5640):**

  ```lm2
  number\decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decQuad.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-116) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4da224abc3359f56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5767)

  **Call shape [`decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5767):**

  ```lm2
  number\decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decQuad.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-117) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_18fe58ef3ee48548).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6276)

  **Call shape [`decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6276):**

  ```lm2
  number\decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decQuad.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-168) · [LMX adapter: number.lm2:6269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6269) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7cb9e2645af1a6b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6420)

  Format-dependent utilities

  **Call shape [`decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6420):**

  ```lm2
  number\decimal\decnumber\decimal128IsCanonical(input_arg1)
  ```

  **C implementation:** [decimal128.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-473)

  Source: [decimal128.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-77) · [LMX adapter: number.lm2:6414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6414) · [decimal128.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-78) · [LMX adapter: number.lm2:6414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6414)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_adc44cfb9b739ddd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect.

- [`number\decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6431)

  Format-dependent utilities

  **Call shape [`decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6431):**

  ```lm2
  number\decimal\decnumber\decimal32IsCanonical(input_arg1)
  ```

  <a id="worked-capi_6a5b88abb3794986"></a>
  **LMX example · `decimal32IsCanonical`**

  Record the answer from `decimal32IsCanonical` and count true results.

  ```lm2
  int: matches := 0
  uint32_t: flag := number\decimal\decnumber\decimal32IsCanonical(inputDecimal321)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [decimal32.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-400)

  Source: [decimal32.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-77) · [LMX adapter: number.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6425) · [decimal32.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-78) · [LMX adapter: number.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a5b88abb3794986).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
