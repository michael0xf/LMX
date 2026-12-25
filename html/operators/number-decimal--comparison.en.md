# Comparison and number classification

Comparison and number classification — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number.decimal`.

Numerical comparison, classification and total ordering of representations answer different questions. Operations account for special values including NaNs and infinities; total-order variants also order those representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3612) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6860) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number.decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L5995)

  Non-computational

  **Call shape [`decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L5995):**

  ```lm2
  number.decimal\decnumber\decDoubleClass(input_arg1)
  ```

  <a id="worked-capi_ac31d07fe619328e"></a>
  **LMX example · `decDoubleClass`**

  Collect the inputs of `decDoubleClass` in one method description.

  ```lm2
  ReadDecDoubleClass:
      const: inputDecDouble1 :@number.decimal\decnumber\decDouble
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decDoubleClass(inputDecDouble1)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decDouble.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-127) · [LMX adapter: number.lm2:5989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5989) · [decDouble.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-128) · [LMX adapter: number.lm2:5989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac31d07fe619328e).

  <a id="reading-method-capi_ac31d07fe619328e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4459)

  Comparisons

  **Call shape [`decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4459):**

  ```lm2
  number.decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decDouble.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-114) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decDouble.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-115) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e80856618a2dc53b).

  <a id="reading-method-capi_e80856618a2dc53b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4467)

  **Call shape [`decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4467):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decDouble.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-116) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e4a024fb58323a1a).

  <a id="reading-method-capi_e4a024fb58323a1a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4396)

  **Call shape [`decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4396):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decDouble.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-117) · [LMX adapter: number.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4388) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df373fc79bf7b89b).

  <a id="reading-method-capi_df373fc79bf7b89b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4403)

  **Call shape [`decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4403):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decDouble.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-118) · [LMX adapter: number.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4388) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_43585de139fb4697).

  <a id="reading-method-capi_43585de139fb4697"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4410)

  **Call shape [`decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4410):**

  ```lm2
  number.decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decDouble.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-125) · [LMX adapter: number.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4388) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0506323f97833766).

  <a id="reading-method-capi_0506323f97833766"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6018)

  **Call shape [`decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6018):**

  ```lm2
  number.decimal\decnumber\decDoubleIsCanonical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decDouble.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-131) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4a7f56397e24ee6d).

  <a id="reading-method-capi_4a7f56397e24ee6d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6023)

  **Call shape [`decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6023):**

  ```lm2
  number.decimal\decnumber\decDoubleIsFinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decDouble.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-132) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_398a2b6688534158).

  <a id="reading-method-capi_398a2b6688534158"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6028)

  **Call shape [`decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6028):**

  ```lm2
  number.decimal\decnumber\decDoubleIsInfinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decDouble.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-133) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1ca5b3ed73203a21).

  <a id="reading-method-capi_1ca5b3ed73203a21"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6033)

  **Call shape [`decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6033):**

  ```lm2
  number.decimal\decnumber\decDoubleIsInteger(input_arg1)
  ```

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decDouble.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-134) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5cc161ad10837f8b).

  <a id="reading-method-capi_5cc161ad10837f8b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6039)

  **Call shape [`decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6039):**

  ```lm2
  number.decimal\decnumber\decDoubleIsLogical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decDouble.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-135) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12a28dbd936a32bc).

  <a id="reading-method-capi_12a28dbd936a32bc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6044)

  **Call shape [`decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6044):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNaN(input_arg1)
  ```

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decDouble.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-136) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_44a72f80968ce10c).

  <a id="reading-method-capi_44a72f80968ce10c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6049)

  **Call shape [`decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6049):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNegative(input_arg1)
  ```

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decDouble.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-137) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_daa6dc5e7999144d).

  <a id="reading-method-capi_daa6dc5e7999144d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6054)

  **Call shape [`decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6054):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decDouble.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-138) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cc33c931d917a987).

  <a id="reading-method-capi_cc33c931d917a987"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6059)

  **Call shape [`decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6059):**

  ```lm2
  number.decimal\decnumber\decDoubleIsPositive(input_arg1)
  ```

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decDouble.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-139) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a56cc3076209d46).

  <a id="reading-method-capi_5a56cc3076209d46"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6064)

  **Call shape [`decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6064):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSignaling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decDouble.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-140) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8eaa789ff815b49e).

  <a id="reading-method-capi_8eaa789ff815b49e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6069)

  **Call shape [`decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6069):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSignalling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decDouble.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-141) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc4730646dcaa3da).

  <a id="reading-method-capi_bc4730646dcaa3da"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6074)

  **Call shape [`decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6074):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSigned(input_arg1)
  ```

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decDouble.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-142) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df97131449046316).

  <a id="reading-method-capi_df97131449046316"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6079)

  **Call shape [`decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6079):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSubnormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decDouble.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-143) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7d1b531edc0266d5).

  <a id="reading-method-capi_7d1b531edc0266d5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6084)

  **Call shape [`decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6084):**

  ```lm2
  number.decimal\decnumber\decDoubleIsZero(input_arg1)
  ```

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decDouble.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-144) · [LMX adapter: number.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6008) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7546796e9f90586a).

  <a id="reading-method-capi_7546796e9f90586a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4491)

  **Call shape [`decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4491):**

  ```lm2
  number.decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decDouble.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-91) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2ce065a21db61d3a).

  <a id="reading-method-capi_2ce065a21db61d3a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4499)

  **Call shape [`decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4499):**

  ```lm2
  number.decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decDouble.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-92) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fa1213c6f40e529e).

  <a id="reading-method-capi_fa1213c6f40e529e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4507)

  **Call shape [`decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4507):**

  ```lm2
  number.decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decDouble.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-93) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_10439ad64401696e).

  <a id="reading-method-capi_10439ad64401696e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4515)

  **Call shape [`decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4515):**

  ```lm2
  number.decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decDouble.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-94) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b6bfe87e5664498).

  <a id="reading-method-capi_6b6bfe87e5664498"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4642)

  **Call shape [`decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4642):**

  ```lm2
  number.decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decDouble.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-95) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b6b96432816e3d0a).

  <a id="reading-method-capi_b6b96432816e3d0a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L5976)

  **Call shape [`decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L5976):**

  ```lm2
  number.decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decDouble.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-146) · [LMX adapter: number.lm2:5970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5970) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_de9c8b8a5f57a236).

  <a id="reading-method-capi_de9c8b8a5f57a236"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6266)

  Format-dependent utilities

  **Call shape [`decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6266):**

  ```lm2
  number.decimal\decnumber\decimal64IsCanonical(input_arg1)
  ```

  **C implementation:** [decimal64.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-462)

  Source: [decimal64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-79) · [LMX adapter: number.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6260) · [decimal64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-80) · [LMX adapter: number.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9c772766a00cc46f).

  <a id="reading-method-capi_9c772766a00cc46f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |
| `a`, `b`, `dec`, `result`, `nanresult` | In mpdecimal, `a`/`b` are compared values and `dec` the predicate input; `result` receives a decimal result and `nanresult` a NaN-comparison result. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number.decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3820)

  Utilities

  **Call shape [`decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3820):**

  ```lm2
  number.decimal\decnumber\decNumberClass(input_arg1 input_arg2)
  ```

  <a id="worked-capi_975d5892d3a7c2ba"></a>
  **LMX example · `decNumberClass`**

  Collect the inputs of `decNumberClass` in one method description.

  ```lm2
  ReadDecNumberClass:
      const: inputDecNumber1 :@number.decimal\decnumber\decNumber
      inputDecContext2 :@number.decimal\decnumber\decContext
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decNumberClass(inputDecNumber1 inputDecContext2)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decNumber.c:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3297)

  Source: [decNumber.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-150) · [LMX adapter: number.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3812) · [decNumber.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-151) · [LMX adapter: number.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3812)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_975d5892d3a7c2ba).

  <a id="reading-method-capi_975d5892d3a7c2ba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4872)

  **Call shape [`decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4872):**

  ```lm2
  number.decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-853)

  Source: [decNumber.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-113) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_48a8fb30259da612).

  <a id="reading-method-capi_48a8fb30259da612"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4880)

  **Call shape [`decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4880):**

  ```lm2
  number.decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-873)

  Source: [decNumber.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-114) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dcc5568685397e91).

  <a id="reading-method-capi_dcc5568685397e91"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4889)

  **Call shape [`decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4889):**

  ```lm2
  number.decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-894)

  Source: [decNumber.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-115) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9d9d1561aa80c83d).

  <a id="reading-method-capi_9d9d1561aa80c83d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4898)

  **Call shape [`decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4898):**

  ```lm2
  number.decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-915)

  Source: [decNumber.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-116) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-907)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_295b071c8af3b68f).

  <a id="reading-method-capi_295b071c8af3b68f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4816)

  **Call shape [`decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4816):**

  ```lm2
  number.decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3432)

  Source: [decNumber.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-156) · [LMX adapter: number.lm2:4808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4808) · [decNumber.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_240244022eaff9d4).

  <a id="reading-method-capi_240244022eaff9d4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3832)

  Functions for testing decNumbers (normality depends on context)

  **Call shape [`decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3832):**

  ```lm2
  number.decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3514)

  Source: [decNumber.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-164) · [LMX adapter: number.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3824) · [decNumber.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-165) · [LMX adapter: number.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_406b3dd40005bc77).

  <a id="reading-method-capi_406b3dd40005bc77"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3838)

  **Call shape [`decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3838):**

  ```lm2
  number.decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3534)

  Source: [decNumber.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-166) · [LMX adapter: number.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3824) · [decNumber.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_64b5c74b6749fbcd).

  <a id="reading-method-capi_64b5c74b6749fbcd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L4924)

  **Call shape [`decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L4924):**

  ```lm2
  number.decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1532)

  Source: [decNumber.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-125) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_99f1effb978a4964).

  <a id="reading-method-capi_99f1effb978a4964"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4933)

  **Call shape [`decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4933):**

  ```lm2
  number.decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1555)

  Source: [decNumber.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-126) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f3d8c1a3fb1c5518).

  <a id="reading-method-capi_f3d8c1a3fb1c5518"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L4942)

  **Call shape [`decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L4942):**

  ```lm2
  number.decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1578)

  Source: [decNumber.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-127) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_064f0f7cdf65754d).

  <a id="reading-method-capi_064f0f7cdf65754d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L4951)

  **Call shape [`decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L4951):**

  ```lm2
  number.decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1601)

  Source: [decNumber.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-128) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b36e0c0f89b2ffe).

  <a id="reading-method-capi_6b36e0c0f89b2ffe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5137)

  **Call shape [`decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5137):**

  ```lm2
  number.decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1626)

  Source: [decNumber.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-129) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e1df28337a7e007f).

  <a id="reading-method-capi_e1df28337a7e007f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4823)

  **Call shape [`decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4823):**

  ```lm2
  number.decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2571)

  Source: [decNumber.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-141) · [LMX adapter: number.lm2:4808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4808) · [decNumber.c:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e19b2e669755bdc0).

  <a id="reading-method-capi_e19b2e669755bdc0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L9626)

  **Call shape [`mpd_check_nan`](../../docs/core_catalog/bindings/number.lm2#L9626):**

  ```lm2
  number.decimal\mpdecimal\check_nan(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-96)

  Source: [mpdecimal.h.in:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-556) · [LMX adapter: number.lm2:9614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9614) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fc7cb7e461644a1c).

  <a id="reading-method-capi_fc7cb7e461644a1c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L9369)

  **Call shape [`mpd_check_nans`](../../docs/core_catalog/bindings/number.lm2#L9369):**

  ```lm2
  number.decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-107)

  Source: [mpdecimal.h.in:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-557) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_238596d59f321874).

  <a id="reading-method-capi_238596d59f321874"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\class`](../../docs/core_catalog/bindings/number.lm2#L7008)

  Class of an operand. Returns a pointer to the constant name.

  **Call shape [`mpd_class`](../../docs/core_catalog/bindings/number.lm2#L7008):**

  ```lm2
  number.decimal\mpdecimal\class(input_a input_ctx)
  ```

  **C implementation:** [mpdecimal.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2770)

  Source: [mpdecimal.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2768) · [mpdecimal.h.in:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-436) · [LMX adapter: number.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_210e99190114787b).

  <a id="reading-method-capi_210e99190114787b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L7069)

  **Call shape [`mpd_cmp`](../../docs/core_catalog/bindings/number.lm2#L7069):**

  ```lm2
  number.decimal\mpdecimal\cmp(input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-465)

  Source: [mpdecimal.h.in:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-598) · [LMX adapter: number.lm2:7058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7058) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7058)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f8f815a30849e2a4).

  <a id="reading-method-capi_f8f815a30849e2a4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10732)

  Compare the operands using a total order.

  **Call shape [`mpd_cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10732):**

  ```lm2
  number.decimal\mpdecimal\cmp_total(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2381)

  Source: [mpdecimal.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2379) · [mpdecimal.h.in:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-463) · [LMX adapter: number.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8889ab3be814e46d).

  <a id="reading-method-capi_8889ab3be814e46d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10741)

  Compare the magnitude of the operands using a total order.

  **Call shape [`mpd_cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10741):**

  ```lm2
  number.decimal\mpdecimal\cmp_total_mag(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2444)

  Source: [mpdecimal.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2442) · [mpdecimal.h.in:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-464) · [LMX adapter: number.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf962dd08bc51b90).

  <a id="reading-method-capi_cf962dd08bc51b90"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L9381)

  **Call shape [`mpd_compare`](../../docs/core_catalog/bindings/number.lm2#L9381):**

  ```lm2
  number.decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-475)

  Source: [mpdecimal.h.in:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-599) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_513390e4d0eabf7c).

  <a id="reading-method-capi_513390e4d0eabf7c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9393)

  **Call shape [`mpd_compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9393):**

  ```lm2
  number.decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-485)

  Source: [mpdecimal.h.in:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-600) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_940d8725ef7370e8).

  <a id="reading-method-capi_940d8725ef7370e8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L8844)

  Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total`](../../docs/core_catalog/bindings/number.lm2#L8844):**

  ```lm2
  number.decimal\mpdecimal\compare_total(input_result input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2433)

  Source: [mpdecimal.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2427) · [mpdecimal.h.in:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-465) · [LMX adapter: number.lm2:8831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8831)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_14e96d582e165003).

  <a id="reading-method-capi_14e96d582e165003"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8856)

  Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

  **Call shape [`mpd_compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8856):**

  ```lm2
  number.decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2463)

  Source: [mpdecimal.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2457) · [mpdecimal.h.in:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-466) · [LMX adapter: number.lm2:8831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8831)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e6a9e9adeb873489).

  <a id="reading-method-capi_e6a9e9adeb873489"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9432)

  **Call shape [`mpd_copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9432):**

  ```lm2
  number.decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

  Source: [mpdecimal.h.in:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-586) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_143cf3cda58797c6).

  <a id="reading-method-capi_143cf3cda58797c6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10767)

  Canonical

  **Call shape [`mpd_iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10767):**

  ```lm2
  number.decimal\mpdecimal\iscanonical(input_dec)
  ```

  **C implementation:** [mpdecimal.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-265)

  Source: [mpdecimal.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-263) · [mpdecimal.h.in:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-691) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a2f12331cb3937ba).

  <a id="reading-method-capi_a2f12331cb3937ba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10774)

  Data of decimal is const

  **Call shape [`mpd_isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10774):**

  ```lm2
  number.decimal\mpdecimal\isconst_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-440)

  Source: [mpdecimal.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-438) · [mpdecimal.h.in:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-725) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71ec1312554d65d6).

  <a id="reading-method-capi_71ec1312554d65d6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10781)

  Dynamic decimal

  **Call shape [`mpd_isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10781):**

  ```lm2
  number.decimal\mpdecimal\isdynamic(input_dec)
  ```

  **C implementation:** [mpdecimal.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-405)

  Source: [mpdecimal.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-403) · [mpdecimal.h.in:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-720) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e5c6e384e7409b8).

  <a id="reading-method-capi_5e5c6e384e7409b8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10788)

  Data of decimal is dynamic

  **Call shape [`mpd_isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10788):**

  ```lm2
  number.decimal\mpdecimal\isdynamic_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-419)

  Source: [mpdecimal.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-417) · [mpdecimal.h.in:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-722) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d73a84583b8f4765).

  <a id="reading-method-capi_d73a84583b8f4765"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L10795)

  even decimal, only defined for integers

  **Call shape [`mpd_iseven`](../../docs/core_catalog/bindings/number.lm2#L10795):**

  ```lm2
  number.decimal\mpdecimal\iseven(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Even: Undefined for non-integers!

  </details>

  **C implementation:** [mpdecimal.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1042)

  Source: [mpdecimal.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1040) · [mpdecimal.h.in:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-713) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f5dd710f31057ab6).

  <a id="reading-method-capi_f5dd710f31057ab6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L10802)

  Finite

  **Call shape [`mpd_isfinite`](../../docs/core_catalog/bindings/number.lm2#L10802):**

  ```lm2
  number.decimal\mpdecimal\isfinite(input_dec)
  ```

  **C implementation:** [mpdecimal.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-273)

  Source: [mpdecimal.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-271) · [mpdecimal.h.in:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-692) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a6b415d6a11242a).

  <a id="reading-method-capi_6a6b415d6a11242a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10809)

  Infinite

  **Call shape [`mpd_isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10809):**

  ```lm2
  number.decimal\mpdecimal\isinfinite(input_dec)
  ```

  **C implementation:** [mpdecimal.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-280)

  Source: [mpdecimal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-278) · [mpdecimal.h.in:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-693) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c7b483e2e0620cda).

  <a id="reading-method-capi_c7b483e2e0620cda"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L10816)

  Integer

  **Call shape [`mpd_isinteger`](../../docs/core_catalog/bindings/number.lm2#L10816):**

  ```lm2
  number.decimal\mpdecimal\isinteger(input_dec)
  ```

  **C implementation:** [mpdecimal.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-963)

  Source: [mpdecimal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-961) · [mpdecimal.h.in:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-694) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fd44a07c1065ed64).

  <a id="reading-method-capi_fd44a07c1065ed64"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L10823)

  NaN

  **Call shape [`mpd_isnan`](../../docs/core_catalog/bindings/number.lm2#L10823):**

  ```lm2
  number.decimal\mpdecimal\isnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-287)

  Source: [mpdecimal.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-285) · [mpdecimal.h.in:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-695) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f9b9bcda6a9ed3b3).

  <a id="reading-method-capi_f9b9bcda6a9ed3b3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L10830)

  Negative

  **Call shape [`mpd_isnegative`](../../docs/core_catalog/bindings/number.lm2#L10830):**

  ```lm2
  number.decimal\mpdecimal\isnegative(input_dec)
  ```

  **C implementation:** [mpdecimal.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-294)

  Source: [mpdecimal.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-292) · [mpdecimal.h.in:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-696) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_592e38f9dfe2d49d).

  <a id="reading-method-capi_592e38f9dfe2d49d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L7022)

  Normal

  **Call shape [`mpd_isnormal`](../../docs/core_catalog/bindings/number.lm2#L7022):**

  ```lm2
  number.decimal\mpdecimal\isnormal(input_dec input_ctx)
  ```

  **C implementation:** [mpdecimal.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-350)

  Source: [mpdecimal.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-348) · [mpdecimal.h.in:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-705) · [LMX adapter: number.lm2:7012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7012)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0475f1eeda7df703).

  <a id="reading-method-capi_0475f1eeda7df703"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L10837)

  odd decimal, only defined for integers

  **Call shape [`mpd_isodd`](../../docs/core_catalog/bindings/number.lm2#L10837):**

  ```lm2
  number.decimal\mpdecimal\isodd(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd decimal: Undefined for non-integers!

  </details>

  **C implementation:** [mpdecimal.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1027)

  Source: [mpdecimal.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1025) · [mpdecimal.h.in:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-711) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e615780f3b646b67).

  <a id="reading-method-capi_e615780f3b646b67"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10844)

  odd coefficient

  **Call shape [`mpd_isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10844):**

  ```lm2
  number.decimal\mpdecimal\isoddcoeff(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd coefficient

  </details>

  **C implementation:** [mpdecimal.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-377)

  Source: [mpdecimal.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-375) · [mpdecimal.h.in:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-709) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68c290204d363445).

  <a id="reading-method-capi_68c290204d363445"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L10587)

  odd word

  **Call shape [`mpd_isoddword`](../../docs/core_catalog/bindings/number.lm2#L10587):**

  ```lm2
  number.decimal\mpdecimal\isoddword(input_word)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Odd word

  </details>

  **C implementation:** [mpdecimal.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-370)

  Source: [mpdecimal.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-368) · [mpdecimal.h.in:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-707) · [LMX adapter: number.lm2:10580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c03cff54fa9a8e02).

  <a id="reading-method-capi_c03cff54fa9a8e02"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L10851)

  Positive

  **Call shape [`mpd_ispositive`](../../docs/core_catalog/bindings/number.lm2#L10851):**

  ```lm2
  number.decimal\mpdecimal\ispositive(input_dec)
  ```

  **C implementation:** [mpdecimal.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-301)

  Source: [mpdecimal.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-299) · [mpdecimal.h.in:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-697) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e041158fb91b2036).

  <a id="reading-method-capi_e041158fb91b2036"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L10858)

  qNaN

  **Call shape [`mpd_isqnan`](../../docs/core_catalog/bindings/number.lm2#L10858):**

  ```lm2
  number.decimal\mpdecimal\isqnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-308)

  Source: [mpdecimal.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-306) · [mpdecimal.h.in:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-698) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8f6cb5d4c8418cfc).

  <a id="reading-method-capi_8f6cb5d4c8418cfc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10865)

  Data of decimal is shared

  **Call shape [`mpd_isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10865):**

  ```lm2
  number.decimal\mpdecimal\isshared_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-433)

  Source: [mpdecimal.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-431) · [mpdecimal.h.in:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-724) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1a75c510f43ce698).

  <a id="reading-method-capi_1a75c510f43ce698"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L10872)

  Signed

  **Call shape [`mpd_issigned`](../../docs/core_catalog/bindings/number.lm2#L10872):**

  ```lm2
  number.decimal\mpdecimal\issigned(input_dec)
  ```

  **C implementation:** [mpdecimal.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-315)

  Source: [mpdecimal.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-313) · [mpdecimal.h.in:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-699) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_358fd1cd648c302d).

  <a id="reading-method-capi_358fd1cd648c302d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L10879)

  sNaN

  **Call shape [`mpd_issnan`](../../docs/core_catalog/bindings/number.lm2#L10879):**

  ```lm2
  number.decimal\mpdecimal\issnan(input_dec)
  ```

  **C implementation:** [mpdecimal.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-322)

  Source: [mpdecimal.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-320) · [mpdecimal.h.in:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-700) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20e50fd967f98896).

  <a id="reading-method-capi_20e50fd967f98896"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L10886)

  Special

  **Call shape [`mpd_isspecial`](../../docs/core_catalog/bindings/number.lm2#L10886):**

  ```lm2
  number.decimal\mpdecimal\isspecial(input_dec)
  ```

  **C implementation:** [mpdecimal.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-329)

  Source: [mpdecimal.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-327) · [mpdecimal.h.in:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-701) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5061a32c3bfa2262).

  <a id="reading-method-capi_5061a32c3bfa2262"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L10893)

  Static decimal

  **Call shape [`mpd_isstatic`](../../docs/core_catalog/bindings/number.lm2#L10893):**

  ```lm2
  number.decimal\mpdecimal\isstatic(input_dec)
  ```

  **C implementation:** [mpdecimal.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-412)

  Source: [mpdecimal.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-410) · [mpdecimal.h.in:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-721) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc6e5530a67a0fb).

  <a id="reading-method-capi_bcc6e5530a67a0fb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10900)

  Data of decimal is static

  **Call shape [`mpd_isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10900):**

  ```lm2
  number.decimal\mpdecimal\isstatic_data(input_dec)
  ```

  **C implementation:** [mpdecimal.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-426)

  Source: [mpdecimal.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-424) · [mpdecimal.h.in:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-723) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_262d570a2a8963ff).

  <a id="reading-method-capi_262d570a2a8963ff"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7031)

  Subnormal

  **Call shape [`mpd_issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7031):**

  ```lm2
  number.decimal\mpdecimal\issubnormal(input_dec input_ctx)
  ```

  **C implementation:** [mpdecimal.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-360)

  Source: [mpdecimal.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-358) · [mpdecimal.h.in:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-706) · [LMX adapter: number.lm2:7012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7012)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e046a8b57bffed16).

  <a id="reading-method-capi_e046a8b57bffed16"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L10907)

  Zero

  **Call shape [`mpd_iszero`](../../docs/core_catalog/bindings/number.lm2#L10907):**

  ```lm2
  number.decimal\mpdecimal\iszero(input_dec)
  ```

  **C implementation:** [mpdecimal.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-336)

  Source: [mpdecimal.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-334) · [mpdecimal.h.in:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-702) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e851652c9faba5b2).

  <a id="reading-method-capi_e851652c9faba5b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10914)

  undefined for special numbers

  **Call shape [`mpd_iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10914):**

  ```lm2
  number.decimal\mpdecimal\iszerocoeff(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Test for zero when specials have been ruled out already

  </details>

  **C implementation:** [mpdecimal.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-343)

  Source: [mpdecimal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-341) · [mpdecimal.h.in:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-703) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a8f774903c308497).

  <a id="reading-method-capi_a8f774903c308497"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\max`](../../docs/core_catalog/bindings/number.lm2#L9442)

  **Call shape [`mpd_max`](../../docs/core_catalog/bindings/number.lm2#L9442):**

  ```lm2
  number.decimal\mpdecimal\max(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

  Source: [mpdecimal.h.in:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-622) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93d79bb5ae1d6dfb).

  <a id="reading-method-capi_93d79bb5ae1d6dfb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L9452)

  **Call shape [`mpd_max_mag`](../../docs/core_catalog/bindings/number.lm2#L9452):**

  ```lm2
  number.decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

  Source: [mpdecimal.h.in:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-623) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a91ab4677f5752cc).

  <a id="reading-method-capi_a91ab4677f5752cc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10137)

  **Call shape [`mpd_maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10137):**

  ```lm2
  number.decimal\mpdecimal\maxcoeff(input_result input_ctx)
  ```

  **C implementation:** [mpsignal.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-126)

  Source: [mpdecimal.h.in:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-559) · [LMX adapter: number.lm2:10121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10121) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1befae0ab82d0953).

  <a id="reading-method-capi_1befae0ab82d0953"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11005)

  **Call shape [`mpd_maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11005):**

  ```lm2
  number.decimal\mpdecimal\maxcontext(input_ctx)
  ```

  **C implementation:** [context.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-86)

  Source: [mpdecimal.h.in:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-271) · [LMX adapter: number.lm2:10988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10988) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2e1278f284eda99b).

  <a id="reading-method-capi_2e1278f284eda99b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\min`](../../docs/core_catalog/bindings/number.lm2#L9462)

  **Call shape [`mpd_min`](../../docs/core_catalog/bindings/number.lm2#L9462):**

  ```lm2
  number.decimal\mpdecimal\min(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

  Source: [mpdecimal.h.in:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-624) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_02d329312e25acd8).

  <a id="reading-method-capi_02d329312e25acd8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L9472)

  **Call shape [`mpd_min_mag`](../../docs/core_catalog/bindings/number.lm2#L9472):**

  ```lm2
  number.decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

  Source: [mpdecimal.h.in:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-625) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f4a3d6c350632d60).

  <a id="reading-method-capi_f4a3d6c350632d60"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L11046)

  Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

  **Call shape [`mpd_minalloc`](../../docs/core_catalog/bindings/number.lm2#L11046):**

  ```lm2
  number.decimal\mpdecimal\minalloc(input_result)
  ```

  **C implementation:** [mpdecimal.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-572)

  Source: [mpdecimal.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-565) · [mpdecimal.h.in:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-793) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_992d33353bcc8903).

  <a id="reading-method-capi_992d33353bcc8903"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L9759)

  **Call shape [`mpd_minus`](../../docs/core_catalog/bindings/number.lm2#L9759):**

  ```lm2
  number.decimal\mpdecimal\minus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

  Source: [mpdecimal.h.in:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-626) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ee73ef4823f9361a).

  <a id="reading-method-capi_ee73ef4823f9361a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8608)

  quiet functions

  **Call shape [`mpd_qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8608):**

  ```lm2
  number.decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check if the operand is NaN, copy to result and return 1 if this is
  the case. Copying can fail since NaNs are allowed to have a payload that
  does not fit in MPD_MINALLOC.

  </details>

  **C implementation:** [mpdecimal.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1622)

  Source: [mpdecimal.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1616) · [mpdecimal.h.in:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-431) · [LMX adapter: number.lm2:8592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_670008978d38ee2a).

  <a id="reading-method-capi_670008978d38ee2a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8880)

  Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

  **Call shape [`mpd_qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8880):**

  ```lm2
  number.decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1641)

  Source: [mpdecimal.c:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1635) · [mpdecimal.h.in:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-433) · [LMX adapter: number.lm2:8861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8861)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcc60070c8ec89c0).

  <a id="reading-method-capi_bcc60070c8ec89c0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L7086)

  Compare two values and return an integer result.

  **Call shape [`mpd_qcmp`](../../docs/core_catalog/bindings/number.lm2#L7086):**

  ```lm2
  number.decimal\mpdecimal\qcmp(input_a input_b input_status)
  ```

  **C implementation:** [mpdecimal.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2326)

  Source: [mpdecimal.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2324) · [mpdecimal.h.in:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-460) · [LMX adapter: number.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_020356dd5cf38d5f).

  <a id="reading-method-capi_020356dd5cf38d5f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L8967)

  Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

  **Call shape [`mpd_qcompare`](../../docs/core_catalog/bindings/number.lm2#L8967):**

  ```lm2
  number.decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2344)

  Source: [mpdecimal.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2338) · [mpdecimal.h.in:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-461) · [LMX adapter: number.lm2:8948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7f9ce503b5d41254).

  <a id="reading-method-capi_7f9ce503b5d41254"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8982)

  Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

  **Call shape [`mpd_qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8982):**

  ```lm2
  number.decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2362)

  Source: [mpdecimal.c:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2360) · [mpdecimal.h.in:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-462) · [LMX adapter: number.lm2:8948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb7fa4825a621ec).

  <a id="reading-method-capi_efb7fa4825a621ec"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L9032)

  Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmax`](../../docs/core_catalog/bindings/number.lm2#L9032):**

  ```lm2
  number.decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416)

  Source: [mpdecimal.c:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5410) · [mpdecimal.h.in:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-475) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e3d6c3a1bd9eabb).

  <a id="reading-method-capi_9e3d6c3a1bd9eabb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9045)

  Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9045):**

  ```lm2
  number.decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452)

  Source: [mpdecimal.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5447) · [mpdecimal.h.in:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-476) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cb14819fcddb332).

  <a id="reading-method-capi_0cb14819fcddb332"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7927)

  Set the coefficient to all nines.

  **Call shape [`mpd_qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7927):**

  ```lm2
  number.decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-786)

  Source: [mpdecimal.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-784) · [mpdecimal.h.in:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-399) · [LMX adapter: number.lm2:7904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7904)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93920f6cab7b1740).

  <a id="reading-method-capi_93920f6cab7b1740"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L9059)

  Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

  **Call shape [`mpd_qmin`](../../docs/core_catalog/bindings/number.lm2#L9059):**

  ```lm2
  number.decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489)

  Source: [mpdecimal.c:5483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5483) · [mpdecimal.h.in:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-477) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8a9ca3aa9ce56c3e).

  <a id="reading-method-capi_8a9ca3aa9ce56c3e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9072)

  Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

  **Call shape [`mpd_qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9072):**

  ```lm2
  number.decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525)

  Source: [mpdecimal.c:5520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5520) · [mpdecimal.h.in:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-478) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2a60ea2ddc2db9a).

  <a id="reading-method-capi_d2a60ea2ddc2db9a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L8733)

  Like the minus operator.

  **Call shape [`mpd_qminus`](../../docs/core_catalog/bindings/number.lm2#L8733):**

  ```lm2
  number.decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244)

  Source: [mpdecimal.c:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6242) · [mpdecimal.h.in:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-479) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8612)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ef03962884862062).

  <a id="reading-method-capi_ef03962884862062"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10749)

  **Call shape [`mpd_same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10749):**

  ```lm2
  number.decimal\mpdecimal\same_quantum(input_a input_b)
  ```

  **C implementation:** [mpdecimal.c:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7536)

  Source: [mpdecimal.h.in:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-451) · [LMX adapter: number.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10723) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efadacc0e1ed6a0d).

  <a id="reading-method-capi_efadacc0e1ed6a0d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L10954)

  0 if dec is positive, 1 if dec is negative

  **Call shape [`mpd_sign`](../../docs/core_catalog/bindings/number.lm2#L10954):**

  ```lm2
  number.decimal\mpdecimal\sign(input_dec)
  ```

  **C implementation:** [mpdecimal.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-384)

  Source: [mpdecimal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-382) · [mpdecimal.h.in:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-715) · [LMX adapter: number.lm2:10947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d34a5e3ddeed4266).

  <a id="reading-method-capi_d34a5e3ddeed4266"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L7964)

  copy sign from another decimal

  **Call shape [`mpd_signcpy`](../../docs/core_catalog/bindings/number.lm2#L7964):**

  ```lm2
  number.decimal\mpdecimal\signcpy(input_result input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy sign from another decimal

  </details>

  **C implementation:** [mpdecimal.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-632)

  Source: [mpdecimal.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-630) · [mpdecimal.h.in:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-736) · [LMX adapter: number.lm2:7946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7946)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6b30829bfd70e2c6).

  <a id="reading-method-capi_6b30829bfd70e2c6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number.decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6119)

  Non-computational

  **Call shape [`decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6119):**

  ```lm2
  number.decimal\decnumber\decQuadClass(input_arg1)
  ```

  <a id="worked-capi_7c6b18ee2f4851bf"></a>
  **LMX example · `decQuadClass`**

  Collect the inputs of `decQuadClass` in one method description.

  ```lm2
  ReadDecQuadClass:
      const: inputDecQuad1 :@number.decimal\decnumber\decQuad
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decQuadClass(inputDecQuad1)
  ```

  Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

  **C implementation:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

  Source: [decQuad.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-149) · [LMX adapter: number.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6113) · [decQuad.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-150) · [LMX adapter: number.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7c6b18ee2f4851bf).

  <a id="reading-method-capi_7c6b18ee2f4851bf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5410)

  Comparisons

  **Call shape [`decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5410):**

  ```lm2
  number.decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

  Source: [decQuad.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-136) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decQuad.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-137) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bfa83fae26e60a31).

  <a id="reading-method-capi_bfa83fae26e60a31"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5418)

  **Call shape [`decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5418):**

  ```lm2
  number.decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

  Source: [decQuad.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-138) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a6707d8706aa3ac).

  <a id="reading-method-capi_6a6707d8706aa3ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5347)

  **Call shape [`decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5347):**

  ```lm2
  number.decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

  Source: [decQuad.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-139) · [LMX adapter: number.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5339) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_53fcd9b15eaddb46).

  <a id="reading-method-capi_53fcd9b15eaddb46"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5354)

  **Call shape [`decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5354):**

  ```lm2
  number.decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

  Source: [decQuad.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-140) · [LMX adapter: number.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5339) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5171d1b1856921dc).

  <a id="reading-method-capi_5171d1b1856921dc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5361)

  **Call shape [`decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5361):**

  ```lm2
  number.decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

  Source: [decQuad.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-147) · [LMX adapter: number.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5339) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15f94310d8d06b44).

  <a id="reading-method-capi_15f94310d8d06b44"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6142)

  **Call shape [`decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6142):**

  ```lm2
  number.decimal\decnumber\decQuadIsCanonical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  Source: [decQuad.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-153) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19c15d4329b203dc).

  <a id="reading-method-capi_19c15d4329b203dc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6147)

  **Call shape [`decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6147):**

  ```lm2
  number.decimal\decnumber\decQuadIsFinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  Source: [decQuad.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-154) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9b6a6db9be4c643b).

  <a id="reading-method-capi_9b6a6db9be4c643b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6152)

  **Call shape [`decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6152):**

  ```lm2
  number.decimal\decnumber\decQuadIsInfinite(input_arg1)
  ```

  **C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  Source: [decQuad.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-157) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_374ed0348890e16a).

  <a id="reading-method-capi_374ed0348890e16a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6157)

  **Call shape [`decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6157):**

  ```lm2
  number.decimal\decnumber\decQuadIsInteger(input_arg1)
  ```

  **C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  Source: [decQuad.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-155) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2b75e21bd76bca36).

  <a id="reading-method-capi_2b75e21bd76bca36"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6163)

  **Call shape [`decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6163):**

  ```lm2
  number.decimal\decnumber\decQuadIsLogical(input_arg1)
  ```

  **C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  Source: [decQuad.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-156) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9aa9d19ac65da2bd).

  <a id="reading-method-capi_9aa9d19ac65da2bd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6168)

  **Call shape [`decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6168):**

  ```lm2
  number.decimal\decnumber\decQuadIsNaN(input_arg1)
  ```

  **C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  Source: [decQuad.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-158) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0a5680cbcf8b3601).

  <a id="reading-method-capi_0a5680cbcf8b3601"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6173)

  **Call shape [`decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6173):**

  ```lm2
  number.decimal\decnumber\decQuadIsNegative(input_arg1)
  ```

  **C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  Source: [decQuad.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-159) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c0cd1e990ad4996c).

  <a id="reading-method-capi_c0cd1e990ad4996c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6178)

  **Call shape [`decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6178):**

  ```lm2
  number.decimal\decnumber\decQuadIsNormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  Source: [decQuad.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-160) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_545ff471fdaa6145).

  <a id="reading-method-capi_545ff471fdaa6145"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6183)

  **Call shape [`decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6183):**

  ```lm2
  number.decimal\decnumber\decQuadIsPositive(input_arg1)
  ```

  **C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  Source: [decQuad.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-161) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e619483da43eae93).

  <a id="reading-method-capi_e619483da43eae93"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6188)

  **Call shape [`decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6188):**

  ```lm2
  number.decimal\decnumber\decQuadIsSignaling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  Source: [decQuad.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-162) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7f62b4e285bd603f).

  <a id="reading-method-capi_7f62b4e285bd603f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6193)

  **Call shape [`decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6193):**

  ```lm2
  number.decimal\decnumber\decQuadIsSignalling(input_arg1)
  ```

  **C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  Source: [decQuad.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-163) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b2e8103fca5dfb4a).

  <a id="reading-method-capi_b2e8103fca5dfb4a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6198)

  **Call shape [`decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6198):**

  ```lm2
  number.decimal\decnumber\decQuadIsSigned(input_arg1)
  ```

  **C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  Source: [decQuad.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-164) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_478e792455e47f00).

  <a id="reading-method-capi_478e792455e47f00"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6203)

  **Call shape [`decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6203):**

  ```lm2
  number.decimal\decnumber\decQuadIsSubnormal(input_arg1)
  ```

  **C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  Source: [decQuad.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-165) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_46b4d449801064a2).

  <a id="reading-method-capi_46b4d449801064a2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6208)

  **Call shape [`decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6208):**

  ```lm2
  number.decimal\decnumber\decQuadIsZero(input_arg1)
  ```

  **C implementation:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  Source: [decQuad.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-166) · [LMX adapter: number.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6132) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_482b7ae5b6eb98b4).

  <a id="reading-method-capi_482b7ae5b6eb98b4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5442)

  **Call shape [`decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5442):**

  ```lm2
  number.decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

  Source: [decQuad.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-113) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d9f1bf633cf763ce).

  <a id="reading-method-capi_d9f1bf633cf763ce"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5450)

  **Call shape [`decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5450):**

  ```lm2
  number.decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

  Source: [decQuad.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-114) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f87f10d2dd7114db).

  <a id="reading-method-capi_f87f10d2dd7114db"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5458)

  **Call shape [`decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5458):**

  ```lm2
  number.decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

  Source: [decQuad.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-115) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_06fe49c682046e35).

  <a id="reading-method-capi_06fe49c682046e35"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5466)

  **Call shape [`decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5466):**

  ```lm2
  number.decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

  Source: [decQuad.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-116) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4da224abc3359f56).

  <a id="reading-method-capi_4da224abc3359f56"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5593)

  **Call shape [`decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5593):**

  ```lm2
  number.decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

  Source: [decQuad.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-117) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_18fe58ef3ee48548).

  <a id="reading-method-capi_18fe58ef3ee48548"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6100)

  **Call shape [`decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6100):**

  ```lm2
  number.decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

  Source: [decQuad.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-168) · [LMX adapter: number.lm2:6094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6094) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7cb9e2645af1a6b7).

  <a id="reading-method-capi_7cb9e2645af1a6b7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6244)

  Format-dependent utilities

  **Call shape [`decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6244):**

  ```lm2
  number.decimal\decnumber\decimal128IsCanonical(input_arg1)
  ```

  **C implementation:** [decimal128.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-473)

  Source: [decimal128.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-77) · [LMX adapter: number.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6238) · [decimal128.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-78) · [LMX adapter: number.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_adc44cfb9b739ddd).

  <a id="reading-method-capi_adc44cfb9b739ddd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect.

- [`number.decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6255)

  Format-dependent utilities

  **Call shape [`decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6255):**

  ```lm2
  number.decimal\decnumber\decimal32IsCanonical(input_arg1)
  ```

  <a id="worked-capi_6a5b88abb3794986"></a>
  **LMX example · `decimal32IsCanonical`**

  Record the answer from `decimal32IsCanonical` and count true results.

  ```lm2
  matches :int 0
  flag :uint32_t number.decimal\decnumber\decimal32IsCanonical(inputDecimal321)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [decimal32.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-400)

  Source: [decimal32.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-77) · [LMX adapter: number.lm2:6249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6249) · [decimal32.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-78) · [LMX adapter: number.lm2:6249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a5b88abb3794986).

  <a id="reading-method-capi_6a5b88abb3794986"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
