# Conversion and formatting

Conversion and formatting — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Choose source and destination representations: text, an integer, an encoded decimal format or a value with configurable precision. Output-buffer size and rounding context belong to the selected conversion.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3613) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6861) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Context whose rounding mode or status is read/modified. |
| `arg2` | New rounding mode, status flags or their text name, as specified by `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6286)

  **Call shape [`decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6286):**

  ```lm2
  number\decimal\decnumber\decContextGetRounding(input_arg1)
  ```

  **C implementation:** [decContext.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-137)

  Source: [decContext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-239) · [LMX adapter: number.lm2:6281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6281) · [decContext.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5e2cb9251bf7022).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6295)

  **Call shape [`decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6295):**

  ```lm2
  number\decimal\decnumber\decContextGetStatus(input_arg1)
  ```

  **C implementation:** [decContext.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-149)

  Source: [decContext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-240) · [LMX adapter: number.lm2:6290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6290) · [decContext.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_674e4e21cf941e37).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4187)

  **Call shape [`decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4187):**

  ```lm2
  number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-195)

  Source: [decContext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-243) · [LMX adapter: number.lm2:4180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4180) · [decContext.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6fe45db96b355dd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4222)

  **Call shape [`decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4222):**

  ```lm2
  number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

  Source: [decContext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-244) · [LMX adapter: number.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4205) · [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91c6a5d7ad010199).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4169)

  **Call shape [`decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4169):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-230)

  Source: [decContext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-245) · [LMX adapter: number.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4162) · [decContext.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a5387950c4e0e44a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4175)

  **Call shape [`decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4175):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-281)

  Source: [decContext.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-246) · [LMX adapter: number.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4162) · [decContext.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d2bb62770d6c37c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4230)

  **Call shape [`decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4230):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

  Source: [decContext.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-247) · [LMX adapter: number.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4205) · [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a94f002b7163f6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5966)

  **Call shape [`decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5966):**

  ```lm2
  number\decimal\decnumber\decContextStatusToString(input_arg1)
  ```

  **C implementation:** [decContext.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-339)

  Source: [decContext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-248) · [LMX adapter: number.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5961) · [decContext.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c71bc50fc8d7dca2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6362)

  **Call shape [`decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6362):**

  ```lm2
  number\decimal\decnumber\decContextTestEndian(input_arg1)
  ```

  <a id="worked-capi_ccd6f7c45cce979e"></a>
  **LMX example · `decContextTestEndian`**

  Compare the result of `decContextTestEndian` with a reference value `expected` of the same type.

  ```lm2
  observed :int32_t number\decimal\decnumber\decContextTestEndian(inputUint8T1)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

  Source: [decContext.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-249) · [LMX adapter: number.lm2:6357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6357) · [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ccd6f7c45cce979e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5986)

  **Call shape [`decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5986):**

  ```lm2
  number\decimal\decnumber\decDoubleClassString(input_arg1)
  ```

  **C implementation:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

  Source: [decDouble.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-129) · [LMX adapter: number.lm2:5981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5981) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_58a8fdece990688d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4353)

  Utilities and conversions, extractors, etc.)

  **Call shape [`decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4353):**

  ```lm2
  number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decDouble.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-58) · [LMX adapter: number.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4338) · [decDouble.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-59) · [LMX adapter: number.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_524743201b16b06f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4305)

  **Call shape [`decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4305):**

  ```lm2
  number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  Source: [decDouble.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-60) · [LMX adapter: number.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4298) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36cf41fa25818e0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4323)

  **Call shape [`decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4323):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decDouble.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-61) · [LMX adapter: number.lm2:4310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4310) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_af51c4a249ca3684).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4333)

  **Call shape [`decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4333):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decDouble.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-62) · [LMX adapter: number.lm2:4310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4310) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_26f5079771c4c267).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4278)

  **Call shape [`decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4278):**

  ```lm2
  number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decDouble.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-63) · [LMX adapter: number.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4268) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d435912bf867284d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4737)

  **Call shape [`decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4737):**

  ```lm2
  number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  Source: [decDouble.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-64) · [LMX adapter: number.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4730) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5119b9490698e524).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4711)

  **Call shape [`decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4711):**

  ```lm2
  number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

  Source: [decDouble.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-65) · [LMX adapter: number.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4702) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3616e30f80687432).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3790)

  **Call shape [`decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3790):**

  ```lm2
  number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decDouble.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-66) · [LMX adapter: number.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3782) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8cc4a09f027a89d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6005)

  **Call shape [`decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6005):**

  ```lm2
  number\decimal\decnumber\decDoubleGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decDouble.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-67) · [LMX adapter: number.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6000) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e3e66e0357ed90f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4293)

  **Call shape [`decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4293):**

  ```lm2
  number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decDouble.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-68) · [LMX adapter: number.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4283) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_021b94c1761dfde4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4725)

  **Call shape [`decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4725):**

  ```lm2
  number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decDouble.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-69) · [LMX adapter: number.lm2:4716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4716) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e40b02f1737c3cf6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3672)

  **Call shape [`decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3672):**

  ```lm2
  number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decDouble.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-70) · [LMX adapter: number.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3666) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_109c66eb999af4c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3767)

  **Call shape [`decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3767):**

  ```lm2
  number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decDouble.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-71) · [LMX adapter: number.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3756) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_290e0a6c1e585755).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3684)

  **Call shape [`decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3684):**

  ```lm2
  number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decDouble.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-72) · [LMX adapter: number.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3677) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a82adc9ec62aa01).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3706)

  **Call shape [`decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3706):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  Source: [decDouble.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-73) · [LMX adapter: number.lm2:3695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3695) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2fb30dd9fa691868).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3715)

  **Call shape [`decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3715):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  Source: [decDouble.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-74) · [LMX adapter: number.lm2:3695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3695) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cde5c427736c1c1b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4679)

  **Call shape [`decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4679):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  Source: [decDouble.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-111) · [LMX adapter: number.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4612) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cfc16077f99843a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4697)

  **Call shape [`decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4697):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  Source: [decDouble.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-110) · [LMX adapter: number.lm2:4684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4684) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_233eabadce4a6f8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3777)

  **Call shape [`decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3777):**

  ```lm2
  number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decDouble.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-75) · [LMX adapter: number.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3756) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_61af29be22baee9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3690)

  **Call shape [`decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3690):**

  ```lm2
  number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decDouble.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-76) · [LMX adapter: number.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3677) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e935c1108fb259f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3730)

  **Call shape [`decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3730):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  Source: [decDouble.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-77) · [LMX adapter: number.lm2:3719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3719) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b4240de2602d6544).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3739)

  **Call shape [`decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3739):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  Source: [decDouble.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-78) · [LMX adapter: number.lm2:3719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3719) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c92702c116dc820c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3751)

  **Call shape [`decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3751):**

  ```lm2
  number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

  Source: [decDouble.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-79) · [LMX adapter: number.lm2:3744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3744) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91b2d0614845c9f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5903)

  decNumber conversions

  **Call shape [`decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5903):**

  ```lm2
  number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-80)

  Source: [decimal64.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-74) · [LMX adapter: number.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5892) · [decimal64.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-75) · [LMX adapter: number.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5892)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4aafd1953b532f3b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5887)

  String conversions

  **Call shape [`decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5887):**

  ```lm2
  number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal64.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-439)

  Source: [decimal64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-69) · [LMX adapter: number.lm2:5875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5875) · [decimal64.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-70) · [LMX adapter: number.lm2:5875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9dbe4699655c028c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4139)

  **Call shape [`decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4139):**

  ```lm2
  number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

  Source: [decimal64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-72) · [LMX adapter: number.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4132) · [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bcceacd8f4e689f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4157)

  **Call shape [`decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4157):**

  ```lm2
  number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2a15a16da9f5038a"></a>
  **LMX example · `decimal64ToNumber`**

  Save the address returned by `decimal64ToNumber` and check it before accessing the data.

  ```lm2
  address :@number\decimal\decnumber\decNumber number\decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal64.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-206)

  Source: [decimal64.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-77) · [LMX adapter: number.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4150) · [decimal64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2a15a16da9f5038a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4145)

  **Call shape [`decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4145):**

  ```lm2
  number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

  Source: [decimal64.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-71) · [LMX adapter: number.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4132) · [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f18520962ce3fbbc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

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

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3632)

  **Call shape [`decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3632):**

  ```lm2
  number\decimal\decnumber\decNumberClassToString(input_arg1)
  ```

  **C implementation:** [decNumber.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3325)

  Source: [decNumber.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-152) · [LMX adapter: number.lm2:3627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3627) · [decNumber.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bd038f274daf88e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4780)

  Conversions

  **Call shape [`decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4780):**

  ```lm2
  number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-334)

  Source: [decNumber.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-98) · [LMX adapter: number.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4772) · [decNumber.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-99) · [LMX adapter: number.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a11de71ff6110661).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4753)

  **Call shape [`decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4753):**

  ```lm2
  number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-478)

  Source: [decNumber.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-101) · [LMX adapter: number.lm2:4742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4742) · [decNumber.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-462)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cd925b4b9fb536c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5214)

  **Call shape [`decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5214):**

  ```lm2
  number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

  Source: [decNumber.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-100) · [LMX adapter: number.lm2:5207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5207) · [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_085f6cd256db992e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3870)

  **Call shape [`decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3870):**

  ```lm2
  number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

  Source: [decNumber.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-106) · [LMX adapter: number.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3863) · [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_59ebd4d203e4d590).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4767)

  **Call shape [`decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4767):**

  ```lm2
  number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

  Source: [decNumber.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-107) · [LMX adapter: number.lm2:4758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4758) · [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7618bd67b05fd75a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3802)

  **Call shape [`decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3802):**

  ```lm2
  number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

  Source: [decNumber.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-103) · [LMX adapter: number.lm2:3795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3795) · [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_808fa7a4ed45747b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3846)

  **Call shape [`decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3846):**

  ```lm2
  number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

  Source: [decNumber.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-105) · [LMX adapter: number.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3825) · [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_950d09c9247538d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5194)

  **Call shape [`decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5194):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3176)

  Source: [decNumber.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-146) · [LMX adapter: number.lm2:5085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5085) · [decNumber.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b2f0ce86c8ecfa2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5202)

  **Call shape [`decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5202):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

  Source: [decNumber.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-147) · [LMX adapter: number.lm2:5085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5085) · [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7baff53195532044).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3808)

  **Call shape [`decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3808):**

  ```lm2
  number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

  Source: [decNumber.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-102) · [LMX adapter: number.lm2:3795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3795) · [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e6d2118bf042bb2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3858)

  **Call shape [`decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3858):**

  ```lm2
  number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

  Source: [decNumber.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-104) · [LMX adapter: number.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3850) · [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b25980f4583e47c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5932)

  Conversions

  **Call shape [`decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5932):**

  ```lm2
  number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decPacked.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-59)

  Source: [decPacked.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-46) · [LMX adapter: number.lm2:5920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5920) · [decPacked.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-47) · [LMX adapter: number.lm2:5920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_695c0b8d0368871a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3649)

  **Call shape [`decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3649):**

  ```lm2
  number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

  Source: [decPacked.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-49) · [LMX adapter: number.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3637) · [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f60686a060749105).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3661)

  Private generic (utility) routine

  **Call shape [`decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3661):**

  ```lm2
  number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1784)

  Source: [decNumberLocal.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-352) · [LMX adapter: number.lm2:3654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3654) · [decNumberLocal.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-354) · [LMX adapter: number.lm2:3654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3654)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_39c38906bbbe35dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10708)

  **Call shape [`mpd_as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10708):**

  ```lm2
  number\decimal\mpdecimal\as_uint128_triple(input_a)
  ```

  **C implementation:** [mpdecimal.c:9140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-9140)

  Source: [mpdecimal.h.in:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-346) · [LMX adapter: number.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10702) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a40066e5124980e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10527)

  coefficient size needed to store 'digits'

  **Call shape [`mpd_digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10527):**

  ```lm2
  number\decimal\mpdecimal\digits_to_size(input_digits)
  ```

  <a id="worked-capi_d2ebf9001f6855f8"></a>
  **LMX example · `mpd_digits_to_size`**

  Collect the inputs of `digits_to_size` in one method description.

  ```lm2
  ReadDigitsToSize:
      digits :number\decimal\mpdecimal\mpd_ssize_t
      return: number\decimal\mpdecimal\mpd_ssize_t
      run:
          return: number\decimal\mpdecimal\digits_to_size(digits)
  ```

  Calling `run` yields a `mpd_ssize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Coefficient size needed to store 'digits'

  </details>

  **C implementation:** [mpdecimal.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-247)

  Source: [mpdecimal.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-245) · [mpdecimal.h.in:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-687) · [LMX adapter: number.lm2:10521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2ebf9001f6855f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L10416)

  **Call shape [`mpd_export_u16`](../../docs/core_catalog/bindings/number.lm2#L10416):**

  ```lm2
  number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **C implementation:** [mpsignal.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-66)

  Source: [mpdecimal.h.in:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-553) · [LMX adapter: number.lm2:10400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10400) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13ce664c69c3655c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L10461)

  **Call shape [`mpd_export_u32`](../../docs/core_catalog/bindings/number.lm2#L10461):**

  ```lm2
  number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **C implementation:** [mpsignal.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-77)

  Source: [mpdecimal.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-554) · [LMX adapter: number.lm2:10445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10445) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a144a1d01f65d62).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L6973)

  Signaling wrappers for the quiet functions in mpdecimal.c.

  **Call shape [`mpd_format`](../../docs/core_catalog/bindings/number.lm2#L6973):**

  ```lm2
  number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
  ```

  **C implementation:** [mpsignal.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-38)

  Source: [mpsignal.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-34) · [mpdecimal.h.in:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-550) · [LMX adapter: number.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6961)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7b783662234827b7).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L6873)

  output to a file

  **Call shape [`mpd_fprint`](../../docs/core_catalog/bindings/number.lm2#L6873):**

  ```lm2
  number\decimal\mpdecimal\fprint(input_file input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following two functions are mainly intended for debugging.

  </details>

  **C implementation:** [io.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1583)

  Source: [io.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1581) · [mpdecimal.h.in:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-385) · [LMX adapter: number.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6865)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d38f4f547251826e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10117)

  **Call shape [`mpd_from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10117):**

  ```lm2
  number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
  ```

  **C implementation:** [mpdecimal.c:8916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8916)

  Source: [mpdecimal.h.in:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-345) · [LMX adapter: number.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10105) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1bbb20a34c40ade4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L7101)

  **Call shape [`mpd_get_i32`](../../docs/core_catalog/bindings/number.lm2#L7101):**

  ```lm2
  number\decimal\mpdecimal\get_i32(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

  Source: [mpdecimal.h.in:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-575) · [LMX adapter: number.lm2:7092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7092) · [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_435e1aecebe478d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L7114)

  **Call shape [`mpd_get_i64`](../../docs/core_catalog/bindings/number.lm2#L7114):**

  ```lm2
  number\decimal\mpdecimal\get_i64(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

  Source: [mpdecimal.h.in:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-578) · [LMX adapter: number.lm2:7105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7105) · [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0afad6e2901594f6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7128)

  convert mpd to signed integer

  **Call shape [`mpd_get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7128):**

  ```lm2
  number\decimal\mpdecimal\get_ssize(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-243)

  Source: [mpsignal.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-241) · [mpdecimal.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-572) · [LMX adapter: number.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5242fb07e1bc2329).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L7163)

  **Call shape [`mpd_get_u32`](../../docs/core_catalog/bindings/number.lm2#L7163):**

  ```lm2
  number\decimal\mpdecimal\get_u32(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

  Source: [mpdecimal.h.in:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-576) · [LMX adapter: number.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7154) · [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b6b75c11601fb0b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L7176)

  **Call shape [`mpd_get_u64`](../../docs/core_catalog/bindings/number.lm2#L7176):**

  ```lm2
  number\decimal\mpdecimal\get_u64(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

  Source: [mpdecimal.h.in:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-579) · [LMX adapter: number.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7167) · [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_712d27a88a56aeaa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L7150)

  **Call shape [`mpd_get_uint`](../../docs/core_catalog/bindings/number.lm2#L7150):**

  ```lm2
  number\decimal\mpdecimal\get_uint(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

  Source: [mpdecimal.h.in:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-573) · [LMX adapter: number.lm2:7132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132) · [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_70c1fc322c4abf05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L10633)

  **Call shape [`mpd_getclamp`](../../docs/core_catalog/bindings/number.lm2#L10633):**

  ```lm2
  number\decimal\mpdecimal\getclamp(input_ctx)
  ```

  **C implementation:** [context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-184)

  Source: [mpdecimal.h.in:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-282) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13172771ffe6e2ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L10639)

  **Call shape [`mpd_getcr`](../../docs/core_catalog/bindings/number.lm2#L10639):**

  ```lm2
  number\decimal\mpdecimal\getcr(input_ctx)
  ```

  **C implementation:** [context.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-190)

  Source: [mpdecimal.h.in:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-283) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_145070c7718f46fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L10669)

  **Call shape [`mpd_getemax`](../../docs/core_catalog/bindings/number.lm2#L10669):**

  ```lm2
  number\decimal\mpdecimal\getemax(input_ctx)
  ```

  **C implementation:** [context.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-154)

  Source: [mpdecimal.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-277) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6fedd5139b965241).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L10675)

  **Call shape [`mpd_getemin`](../../docs/core_catalog/bindings/number.lm2#L10675):**

  ```lm2
  number\decimal\mpdecimal\getemin(input_ctx)
  ```

  **C implementation:** [context.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-160)

  Source: [mpdecimal.h.in:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-278) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a1f18758f1a2cb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L10681)

  **Call shape [`mpd_getprec`](../../docs/core_catalog/bindings/number.lm2#L10681):**

  ```lm2
  number\decimal\mpdecimal\getprec(input_ctx)
  ```

  **C implementation:** [context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-148)

  Source: [mpdecimal.h.in:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-276) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08b7c7e3c17d284b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L10645)

  **Call shape [`mpd_getround`](../../docs/core_catalog/bindings/number.lm2#L10645):**

  ```lm2
  number\decimal\mpdecimal\getround(input_ctx)
  ```

  **C implementation:** [context.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-166)

  Source: [mpdecimal.h.in:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-279) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7c729c39c08813ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L10691)

  **Call shape [`mpd_getstatus`](../../docs/core_catalog/bindings/number.lm2#L10691):**

  ```lm2
  number\decimal\mpdecimal\getstatus(input_ctx)
  ```

  **C implementation:** [context.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-178)

  Source: [mpdecimal.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-281) · [LMX adapter: number.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10685) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff82cbb5d5755068).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L10697)

  **Call shape [`mpd_gettraps`](../../docs/core_catalog/bindings/number.lm2#L10697):**

  ```lm2
  number\decimal\mpdecimal\gettraps(input_ctx)
  ```

  **C implementation:** [context.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-172)

  Source: [mpdecimal.h.in:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-280) · [LMX adapter: number.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10685) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_529227235a96e38d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L7523)

  **Call shape [`mpd_import_u16`](../../docs/core_catalog/bindings/number.lm2#L7523):**

  ```lm2
  number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **C implementation:** [mpsignal.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-48)

  Source: [mpdecimal.h.in:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-551) · [LMX adapter: number.lm2:7507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7507) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7507)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08e799d296751bd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L7570)

  **Call shape [`mpd_import_u32`](../../docs/core_catalog/bindings/number.lm2#L7570):**

  ```lm2
  number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **C implementation:** [mpsignal.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-57)

  Source: [mpdecimal.h.in:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-552) · [LMX adapter: number.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7554) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eccd2c01e9a87a8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6921)

  print conditions to buffer, in list form

  **Call shape [`mpd_lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6921):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
  ```

  **C implementation:** [io.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1503)

  Source: [io.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1501) · [mpdecimal.h.in:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-382) · [LMX adapter: number.lm2:6909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6909)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e760e0d7a553359f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6937)

  print signals to buffer, in list form

  **Call shape [`mpd_lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6937):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
  ```

  **C implementation:** [io.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1539)

  Source: [io.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1537) · [mpdecimal.h.in:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-383) · [LMX adapter: number.lm2:6925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6925)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_36313788b7d65c73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7423)

  **Call shape [`mpd_parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7423):**

  ```lm2
  number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
  ```

  **C implementation:** [io.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-790)

  Source: [mpdecimal.h.in:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-373) · [LMX adapter: number.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7413) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7413)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a808ad21e2c84351).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L10964)

  **Call shape [`mpd_print`](../../docs/core_catalog/bindings/number.lm2#L10964):**

  ```lm2
  number\decimal\mpdecimal\print(input_dec)
  ```

  **C implementation:** [io.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1598)

  Source: [mpdecimal.h.in:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-387) · [LMX adapter: number.lm2:10959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10959) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8aadd68b829eada2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10440)

  Convert an integer mpd_t to a multiprecision integer with base <= 2**16. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape [`mpd_qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10440):**

  ```lm2
  number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If rdata is NULL, space is allocated by the function and rlen is irrelevant.
  In case of an error any allocated storage is freed and rdata is set back to
  NULL.

  If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
  functions and rlen MUST be correct. If necessary, the function will resize
  rdata. In case of an error the caller must free rdata.

  </details>

  **C implementation:** [mpdecimal.c:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8522)

  Source: [mpdecimal.c:8506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8506) · [mpdecimal.h.in:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-540) · [LMX adapter: number.lm2:10421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9647db99b3d1b28f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10485)

  Convert an integer mpd_t to a multiprecision integer with base<=UINT32_MAX. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape [`mpd_qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10485):**

  ```lm2
  number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If rdata is NULL, space is allocated by the function and rlen is irrelevant.
  In case of an error any allocated storage is freed and rdata is set back to
  NULL.

  If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
  functions and rlen MUST be correct. If necessary, the function will resize
  rdata. In case of an error the caller must free rdata.

  </details>

  **C implementation:** [mpdecimal.c:8601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8601)

  Source: [mpdecimal.c:8585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8585) · [mpdecimal.h.in:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-542) · [LMX adapter: number.lm2:10466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0805eaa8914e5267).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L6956)

  **Call shape [`mpd_qformat`](../../docs/core_catalog/bindings/number.lm2#L6956):**

  ```lm2
  number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
  ```

  **C implementation:** [io.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1413)

  Source: [mpdecimal.h.in:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-375) · [LMX adapter: number.lm2:6942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6942) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:6942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9debdd19922f91b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7054)

  Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

  **Call shape [`mpd_qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7054):**

  ```lm2
  number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
  ```

  **C implementation:** [io.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1256)

  Source: [io.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1250) · [mpdecimal.h.in:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-374) · [LMX adapter: number.lm2:7037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_decd3c79bbfa1a25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7191)

  quietly get an int32_t from a decimal

  **Call shape [`mpd_qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7191):**

  ```lm2
  number\decimal\mpdecimal\qget_i32(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1557) · [mpdecimal.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1605)

  Source: [mpdecimal.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1555) · [mpdecimal.h.in:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-424) · [LMX adapter: number.lm2:7181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e35051f12bc7545).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7205)

  quietly get an int64_t from a decimal

  **Call shape [`mpd_qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7205):**

  ```lm2
  number\decimal\mpdecimal\qget_i64(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1531) · [mpdecimal.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1587)

  Source: [mpdecimal.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1529) · [mpdecimal.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-427) · [LMX adapter: number.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7195)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_41254ebc3e87e90a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7219)

  quietly get a C integer type from an mpd_t

  **Call shape [`mpd_qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7219):**

  ```lm2
  number\decimal\mpdecimal\qget_ssize(input_dec input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly get an mpd_ssize_t from a decimal

  </details>

  **C implementation:** [mpdecimal.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1412)

  Source: [mpdecimal.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1410) · [mpdecimal.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-419) · [LMX adapter: number.lm2:7209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17241ea38e45538a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7256)

  quietly get a uint32_t from a decimal

  **Call shape [`mpd_qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7256):**

  ```lm2
  number\decimal\mpdecimal\qget_u32(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1538) · [mpdecimal.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1598)

  Source: [mpdecimal.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1536) · [mpdecimal.h.in:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-425) · [LMX adapter: number.lm2:7246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_dc79ed094fd93a9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7270)

  quietly get a uint64_t from a decimal

  **Call shape [`mpd_qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7270):**

  ```lm2
  number\decimal\mpdecimal\qget_u64(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1524) · [mpdecimal.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1577)

  Source: [mpdecimal.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1522) · [mpdecimal.h.in:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-428) · [LMX adapter: number.lm2:7260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e1fc065c9085093b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7242)

  Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

  **Call shape [`mpd_qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7242):**

  ```lm2
  number\decimal\mpdecimal\qget_uint(input_dec input_status)
  ```

  **C implementation:** [mpdecimal.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1398)

  Source: [mpdecimal.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1390) · [mpdecimal.h.in:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-421) · [LMX adapter: number.lm2:7223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d90f35955c7ddbdf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7502)

  Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape [`mpd_qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7502):**

  ```lm2
  number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:8684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8684)

  Source: [mpdecimal.c:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8679) · [mpdecimal.h.in:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-534) · [LMX adapter: number.lm2:7481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_28e1cc46235459ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7549)

  Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape [`mpd_qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7549):**

  ```lm2
  number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:8738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8738)

  Source: [mpdecimal.c:8733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8733) · [mpdecimal.h.in:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-537) · [LMX adapter: number.lm2:7528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2d674b5c4eb091cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8793)

  **Call shape [`mpd_qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8793):**

  ```lm2
  number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

  Source: [mpdecimal.h.in:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-469) · [LMX adapter: number.lm2:8613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8613) · [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6ac06cb7ec3cc9c9).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8805)

  **Call shape [`mpd_qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8805):**

  ```lm2
  number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

  Source: [mpdecimal.h.in:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-468) · [LMX adapter: number.lm2:8613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8613) · [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8956a9c8b7048a50).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7589)

  quietly set a decimal from an int32_t

  **Call shape [`mpd_qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7589):**

  ```lm2
  number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1183)

  Source: [mpdecimal.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1181) · [mpdecimal.h.in:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-403) · [LMX adapter: number.lm2:7575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_30a11435d6e09686).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7646)

  quietly set a decimal from an int64_t

  **Call shape [`mpd_qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7646):**

  ```lm2
  number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1262)

  Source: [mpdecimal.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1260) · [mpdecimal.h.in:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-407) · [LMX adapter: number.lm2:7632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e90730f1fcd7cc7e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7700)

  quietly set a decimal from an int64_t, use a maxcontext for conversion

  **Call shape [`mpd_qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7700):**

  ```lm2
  number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1274)

  Source: [mpdecimal.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1272) · [mpdecimal.h.in:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-409) · [LMX adapter: number.lm2:7689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c79286b082b0cf21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7734)

  quietly assign a C integer type to an mpd_t

  **Call shape [`mpd_qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7734):**

  ```lm2
  number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly set a decimal from an mpd_ssize_t

  </details>

  **C implementation:** [mpdecimal.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1165)

  Source: [mpdecimal.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1163) · [mpdecimal.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-401) · [LMX adapter: number.lm2:7720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a477bc711ace37b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7443)

  assignment from a string

  **Call shape [`mpd_qset_string`](../../docs/core_catalog/bindings/number.lm2#L7443):**

  ```lm2
  number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert a character string to a decimal

  </details>

  **C implementation:** [io.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-198)

  Source: [io.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-196) · [mpdecimal.h.in:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-389) · [LMX adapter: number.lm2:7428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b790c46b3c00b5e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7476)

  convert a character string to a decimal, use a maxcontext for conversion

  **Call shape [`mpd_qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7476):**

  ```lm2
  number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
  ```

  **C implementation:** [io.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-330)

  Source: [io.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-328) · [mpdecimal.h.in:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-391) · [LMX adapter: number.lm2:7464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7464)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c6a984297435eba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10193)

  quietly set a decimal from a uint32_t

  **Call shape [`mpd_qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10193):**

  ```lm2
  number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1191)

  Source: [mpdecimal.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1189) · [mpdecimal.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-405) · [LMX adapter: number.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac12e26543937568).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10267)

  quietly set a decimal from a uint64_t

  **Call shape [`mpd_qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10267):**

  ```lm2
  number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1295)

  Source: [mpdecimal.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1293) · [mpdecimal.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-408) · [LMX adapter: number.lm2:10253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_beabe232dc00a5ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10321)

  quietly set a decimal from a uint64_t, use a maxcontext for conversion

  **Call shape [`mpd_qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10321):**

  ```lm2
  number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1307)

  Source: [mpdecimal.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1305) · [mpdecimal.h.in:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-410) · [LMX adapter: number.lm2:10310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b38e775e5300a3e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7860)

  quietly set a decimal from an mpd_uint_t

  **Call shape [`mpd_qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7860):**

  ```lm2
  number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1174)

  Source: [mpdecimal.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1172) · [mpdecimal.h.in:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-404) · [LMX adapter: number.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e47ba39072b00e2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7309)

  **Call shape [`mpd_qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7309):**

  ```lm2
  number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
  ```

  **C implementation:** [context.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-257)

  Source: [mpdecimal.h.in:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-291) · [LMX adapter: number.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7301) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7bc1d0ca456c40b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7316)

  **Call shape [`mpd_qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7316):**

  ```lm2
  number\decimal\mpdecimal\qsetcr(input_ctx input_c)
  ```

  **C implementation:** [context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-267)

  Source: [mpdecimal.h.in:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-292) · [LMX adapter: number.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7301) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b3defecdc90d59ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7341)

  **Call shape [`mpd_qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7341):**

  ```lm2
  number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
  ```

  **C implementation:** [context.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-207)

  Source: [mpdecimal.h.in:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-286) · [LMX adapter: number.lm2:7333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7333) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_badf01ca7f5be8f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7353)

  **Call shape [`mpd_qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7353):**

  ```lm2
  number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
  ```

  **C implementation:** [context.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-217)

  Source: [mpdecimal.h.in:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-287) · [LMX adapter: number.lm2:7345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7345) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7345)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0dfc82c6c596b814).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7365)

  **Call shape [`mpd_qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7365):**

  ```lm2
  number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
  ```

  **C implementation:** [context.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-197)

  Source: [mpdecimal.h.in:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-285) · [LMX adapter: number.lm2:7357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7357) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7357)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5629f1f936262237).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7328)

  **Call shape [`mpd_qsetround`](../../docs/core_catalog/bindings/number.lm2#L7328):**

  ```lm2
  number\decimal\mpdecimal\qsetround(input_ctx input_newround)
  ```

  **C implementation:** [context.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-227)

  Source: [mpdecimal.h.in:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-288) · [LMX adapter: number.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7320) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7320)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb307872f0d6af7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7389)

  **Call shape [`mpd_qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7389):**

  ```lm2
  number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
  ```

  **C implementation:** [context.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-247)

  Source: [mpdecimal.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-290) · [LMX adapter: number.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7381) · [context.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_00050a387be62d53).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7396)

  **Call shape [`mpd_qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7396):**

  ```lm2
  number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
  ```

  **C implementation:** [context.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-237)

  Source: [mpdecimal.h.in:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-289) · [LMX adapter: number.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7381) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_33ac85a9f1945ec6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7602)

  quietly set a static decimal from an int32_t

  **Call shape [`mpd_qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7602):**

  ```lm2
  number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1131)

  Source: [mpdecimal.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1129) · [mpdecimal.h.in:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-415) · [LMX adapter: number.lm2:7575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e163903178c6d215).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7659)

  quietly set a static decimal from an int64_t

  **Call shape [`mpd_qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7659):**

  ```lm2
  number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1148)

  Source: [mpdecimal.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1146) · [mpdecimal.h.in:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-667) · [LMX adapter: number.lm2:7632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13254895d9bdcdab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7747)

  quietly assign a C integer type to an mpd_t with a static coefficient

  **Call shape [`mpd_qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7747):**

  ```lm2
  number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly set a static decimal from an mpd_ssize_t

  </details>

  **C implementation:** [mpdecimal.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1097)

  Source: [mpdecimal.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1095) · [mpdecimal.h.in:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-413) · [LMX adapter: number.lm2:7720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cebec6b55f2d282).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10206)

  quietly set a static decimal from a uint32_t

  **Call shape [`mpd_qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10206):**

  ```lm2
  number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1139)

  Source: [mpdecimal.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1137) · [mpdecimal.h.in:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-417) · [LMX adapter: number.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_811b08b4f675a6e2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10280)

  quietly set a static decimal from a uint64_t

  **Call shape [`mpd_qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10280):**

  ```lm2
  number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1156)

  Source: [mpdecimal.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1154) · [mpdecimal.h.in:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-668) · [LMX adapter: number.lm2:10253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e942bb9198ed978d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7873)

  quietly set a static decimal from an mpd_uint_t

  **Call shape [`mpd_qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7873):**

  ```lm2
  number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1122)

  Source: [mpdecimal.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1120) · [mpdecimal.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-416) · [LMX adapter: number.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f37720e9e6a0f6bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9806)

  **Call shape [`mpd_round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9806):**

  ```lm2
  number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

  Source: [mpdecimal.h.in:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-644) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9631) · [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_86352a1681e974ab).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9816)

  **Call shape [`mpd_round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9816):**

  ```lm2
  number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

  Source: [mpdecimal.h.in:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-643) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9631) · [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b9c598e307f2610e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11054)

  Set data to const

  **Call shape [`mpd_set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11054):**

  ```lm2
  number\decimal\mpdecimal\set_const_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-717)

  Source: [mpdecimal.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-715) · [mpdecimal.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-748) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7cdd6d59b4a78de9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11061)

  Set to dynamic

  **Call shape [`mpd_set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11061):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic(input_result)
  ```

  **C implementation:** [mpdecimal.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-680)

  Source: [mpdecimal.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-678) · [mpdecimal.h.in:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-743) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_696c1de3b48d09ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11068)

  Set data to dynamic

  **Call shape [`mpd_set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11068):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-694)

  Source: [mpdecimal.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-692) · [mpdecimal.h.in:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-745) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7fa2e124afca33ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L10334)

  Set flags, preserving memory attributes.

  **Call shape [`mpd_set_flags`](../../docs/core_catalog/bindings/number.lm2#L10334):**

  ```lm2
  number\decimal\mpdecimal\set_flags(input_result input_flags)
  ```

  **C implementation:** [mpdecimal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-732)

  Source: [mpdecimal.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-730) · [mpdecimal.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-750) · [LMX adapter: number.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a879a9d551a11b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7617)

  **Call shape [`mpd_set_i32`](../../docs/core_catalog/bindings/number.lm2#L7617):**

  ```lm2
  number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

  Source: [mpdecimal.h.in:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-565) · [LMX adapter: number.lm2:7607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7607) · [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_06e17d7748be1163).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7674)

  **Call shape [`mpd_set_i64`](../../docs/core_catalog/bindings/number.lm2#L7674):**

  ```lm2
  number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

  Source: [mpdecimal.h.in:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-569) · [LMX adapter: number.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7664) · [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb87744862b1323b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11075)

  Set infinity

  **Call shape [`mpd_set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11075):**

  ```lm2
  number\decimal\mpdecimal\set_infinity(input_result)
  ```

  **C implementation:** [mpdecimal.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-642)

  Source: [mpdecimal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-640) · [mpdecimal.h.in:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-738) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c9572159f27bf97).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L11082)

  Set to negative

  **Call shape [`mpd_set_negative`](../../docs/core_catalog/bindings/number.lm2#L11082):**

  ```lm2
  number\decimal\mpdecimal\set_negative(input_result)
  ```

  **C implementation:** [mpdecimal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-666)

  Source: [mpdecimal.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-664) · [mpdecimal.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-741) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fb680819e2214c44).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L11089)

  Set to positive

  **Call shape [`mpd_set_positive`](../../docs/core_catalog/bindings/number.lm2#L11089):**

  ```lm2
  number\decimal\mpdecimal\set_positive(input_result)
  ```

  **C implementation:** [mpdecimal.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-673)

  Source: [mpdecimal.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-671) · [mpdecimal.h.in:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-742) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_62db07bba1f38cc0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11096)

  Set qNaN

  **Call shape [`mpd_set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11096):**

  ```lm2
  number\decimal\mpdecimal\set_qnan(input_result)
  ```

  **C implementation:** [mpdecimal.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-650)

  Source: [mpdecimal.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-648) · [mpdecimal.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-739) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c2f97f04a02f75a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11103)

  Set data to shared

  **Call shape [`mpd_set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11103):**

  ```lm2
  number\decimal\mpdecimal\set_shared_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-709)

  Source: [mpdecimal.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-707) · [mpdecimal.h.in:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-747) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_845fb43957813535).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L10346)

  Set sign

  **Call shape [`mpd_set_sign`](../../docs/core_catalog/bindings/number.lm2#L10346):**

  ```lm2
  number\decimal\mpdecimal\set_sign(input_result input_sign)
  ```

  **C implementation:** [mpdecimal.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-624)

  Source: [mpdecimal.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-622) · [mpdecimal.h.in:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-735) · [LMX adapter: number.lm2:10338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcabcce5036cb73e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L11110)

  Set sNaN

  **Call shape [`mpd_set_snan`](../../docs/core_catalog/bindings/number.lm2#L11110):**

  ```lm2
  number\decimal\mpdecimal\set_snan(input_result)
  ```

  **C implementation:** [mpdecimal.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-658)

  Source: [mpdecimal.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-656) · [mpdecimal.h.in:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-740) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f0371a9040fc06d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7763)

  set mpd from signed integer

  **Call shape [`mpd_set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7763):**

  ```lm2
  number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-189)

  Source: [mpsignal.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-187) · [mpdecimal.h.in:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-564) · [LMX adapter: number.lm2:7752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a209d3fa84fe84a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L11117)

  Set to static

  **Call shape [`mpd_set_static`](../../docs/core_catalog/bindings/number.lm2#L11117):**

  ```lm2
  number\decimal\mpdecimal\set_static(input_result)
  ```

  **C implementation:** [mpdecimal.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-687)

  Source: [mpdecimal.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-685) · [mpdecimal.h.in:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-744) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fe43a77da9c31e6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11124)

  Set data to static

  **Call shape [`mpd_set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11124):**

  ```lm2
  number\decimal\mpdecimal\set_static_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-701)

  Source: [mpdecimal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-699) · [mpdecimal.h.in:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-746) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99cd67865d0c4ad2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7459)

  **Call shape [`mpd_set_string`](../../docs/core_catalog/bindings/number.lm2#L7459):**

  ```lm2
  number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
  ```

  **C implementation:** [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

  Source: [mpdecimal.h.in:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-558) · [LMX adapter: number.lm2:7448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7448) · [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb39b3f1d3245c8c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L10221)

  **Call shape [`mpd_set_u32`](../../docs/core_catalog/bindings/number.lm2#L10221):**

  ```lm2
  number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

  Source: [mpdecimal.h.in:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-567) · [LMX adapter: number.lm2:10211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10211) · [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fa9d843549a2d233).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L10295)

  **Call shape [`mpd_set_u64`](../../docs/core_catalog/bindings/number.lm2#L10295):**

  ```lm2
  number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

  Source: [mpdecimal.h.in:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-570) · [LMX adapter: number.lm2:10285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10285) · [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ed1508852758315e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L7889)

  set mpd from unsigned integer

  **Call shape [`mpd_set_uint`](../../docs/core_catalog/bindings/number.lm2#L7889):**

  ```lm2
  number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-216)

  Source: [mpsignal.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-214) · [mpdecimal.h.in:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-566) · [LMX adapter: number.lm2:7878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c061783771108727).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L11131)

  set number of decimal digits in the coefficient

  **Call shape [`mpd_setdigits`](../../docs/core_catalog/bindings/number.lm2#L11131):**

  ```lm2
  number\decimal\mpdecimal\setdigits(input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set digits. Assumption: result->len is initialized and > 0.

  </details>

  **C implementation:** [mpdecimal.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-616)

  Source: [mpdecimal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-614) · [mpdecimal.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-733) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20c51e6173227caf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L10248)

  set to NaN with error flags

  **Call shape [`mpd_seterror`](../../docs/core_catalog/bindings/number.lm2#L10248):**

  ```lm2
  number\decimal\mpdecimal\seterror(input_result input_flags input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set result of NaN with an error status

  </details>

  **C implementation:** [mpdecimal.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1086)

  Source: [mpdecimal.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1084) · [mpdecimal.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-393) · [LMX adapter: number.lm2:10236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d984798d3580c9d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10548)

  Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

  **Call shape [`mpd_setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10548):**

  ```lm2
  number\decimal\mpdecimal\setminalloc(input_n)
  ```

  **C implementation:** [context.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-50)

  Source: [context.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-45) · [mpdecimal.h.in:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-268) · [LMX adapter: number.lm2:10541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_449b5b3db138e472).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L10360)

  set a special with sign and type

  **Call shape [`mpd_setspecial`](../../docs/core_catalog/bindings/number.lm2#L10360):**

  ```lm2
  number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a special number from a triple

  </details>

  **C implementation:** [mpdecimal.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1076)

  Source: [mpdecimal.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1074) · [mpdecimal.h.in:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-395) · [LMX adapter: number.lm2:10351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10351)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_73e9658e26b13252).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6904)

  print conditions to buffer, separated by spaces

  **Call shape [`mpd_snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6904):**

  ```lm2
  number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
  ```

  **C implementation:** [io.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1478)

  Source: [io.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1476) · [mpdecimal.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-381) · [LMX adapter: number.lm2:6894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6894)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2f8fb6fa09f49f91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7627)

  **Call shape [`mpd_sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7627):**

  ```lm2
  number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

  Source: [mpdecimal.h.in:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-561) · [LMX adapter: number.lm2:7607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7607) · [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99e68c4ab8f4d054).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7684)

  **Call shape [`mpd_sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7684):**

  ```lm2
  number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

  Source: [mpdecimal.h.in:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-669) · [LMX adapter: number.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7664) · [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_43d6f20a463f848f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7774)

  set static mpd from signed integer

  **Call shape [`mpd_sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7774):**

  ```lm2
  number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-135)

  Source: [mpsignal.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-133) · [mpdecimal.h.in:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-560) · [LMX adapter: number.lm2:7752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3d124cfe6ed39ab2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10231)

  **Call shape [`mpd_sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10231):**

  ```lm2
  number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

  Source: [mpdecimal.h.in:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-563) · [LMX adapter: number.lm2:10211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10211) · [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db361987e08c9cc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10305)

  **Call shape [`mpd_sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10305):**

  ```lm2
  number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

  Source: [mpdecimal.h.in:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-670) · [LMX adapter: number.lm2:10285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10285) · [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_03cd21ef3f5b8a7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7900)

  set static mpd from unsigned integer

  **Call shape [`mpd_sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7900):**

  ```lm2
  number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-162)

  Source: [mpsignal.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-160) · [mpdecimal.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-562) · [LMX adapter: number.lm2:7878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c380eb506f2570ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L6986)

  **Call shape [`mpd_to_eng`](../../docs/core_catalog/bindings/number.lm2#L6986):**

  ```lm2
  number\decimal\mpdecimal\to_eng(input_dec input_fmt)
  ```

  **C implementation:** [io.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-660)

  Source: [mpdecimal.h.in:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-369) · [LMX adapter: number.lm2:6978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6978) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:6978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_be3b64fd80f351ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10387)

  **Call shape [`mpd_to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10387):**

  ```lm2
  number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
  ```

  **C implementation:** [io.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-680)

  Source: [mpdecimal.h.in:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-371) · [LMX adapter: number.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10377) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_27bc65fbb08e2ac4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L6994)

  output to a string

  **Call shape [`mpd_to_sci`](../../docs/core_catalog/bindings/number.lm2#L6994):**

  ```lm2
  number\decimal\mpdecimal\to_sci(input_dec input_fmt)
  ```

  **C implementation:** [io.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-649)

  Source: [mpdecimal.h.in:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-367) · [LMX adapter: number.lm2:6978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6978) · [mpdecimal.h.in:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-368) · [LMX adapter: number.lm2:6978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c66a0b2cee26d33b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10395)

  **Call shape [`mpd_to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10395):**

  ```lm2
  number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
  ```

  **C implementation:** [io.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-671)

  Source: [mpdecimal.h.in:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-370) · [LMX adapter: number.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10377) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb338f5ca9b58195).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6110)

  **Call shape [`decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6110):**

  ```lm2
  number\decimal\decnumber\decQuadClassString(input_arg1)
  ```

  **C implementation:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

  Source: [decQuad.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-151) · [LMX adapter: number.lm2:6105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6105) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_922396eebd770d02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5304)

  Utilities and conversions, extractors, etc.)

  **Call shape [`decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5304):**

  ```lm2
  number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decQuad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-82) · [LMX adapter: number.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5289) · [decQuad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-83) · [LMX adapter: number.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_72816b36f55f256d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5256)

  **Call shape [`decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5256):**

  ```lm2
  number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  Source: [decQuad.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-84) · [LMX adapter: number.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5249) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d384c570acc8ebe3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5274)

  **Call shape [`decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5274):**

  ```lm2
  number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decQuad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-85) · [LMX adapter: number.lm2:5261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5261) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dc732c1322a4da4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5284)

  **Call shape [`decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5284):**

  ```lm2
  number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decQuad.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-86) · [LMX adapter: number.lm2:5261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5261) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_49daef7eacc123c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5229)

  **Call shape [`decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5229):**

  ```lm2
  number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decQuad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-87) · [LMX adapter: number.lm2:5219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5219) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_05207857cfaa479e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5674)

  **Call shape [`decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5674):**

  ```lm2
  number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  Source: [decQuad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-88) · [LMX adapter: number.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5667) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a1c7d2bb66cd75c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3987)

  **Call shape [`decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3987):**

  ```lm2
  number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decQuad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-89) · [LMX adapter: number.lm2:3979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3979) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6832a3cedc6ae7c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6129)

  **Call shape [`decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6129):**

  ```lm2
  number\decimal\decnumber\decQuadGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decQuad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-90) · [LMX adapter: number.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6124) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3d485108e85aacfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5244)

  **Call shape [`decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5244):**

  ```lm2
  number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decQuad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-91) · [LMX adapter: number.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5234) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e873aac6e620efdd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5662)

  **Call shape [`decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5662):**

  ```lm2
  number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decQuad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-92) · [LMX adapter: number.lm2:5653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5653) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4d4ee9961f2b3304).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3881)

  **Call shape [`decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3881):**

  ```lm2
  number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decQuad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-93) · [LMX adapter: number.lm2:3875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3875) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_33473a4a5ecaf158).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3964)

  **Call shape [`decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3964):**

  ```lm2
  number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decQuad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-94) · [LMX adapter: number.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3953) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d4aabec026564d22).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3893)

  **Call shape [`decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3893):**

  ```lm2
  number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decQuad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-95) · [LMX adapter: number.lm2:3886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3886) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_37dde2db560afc79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3915)

  **Call shape [`decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3915):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  Source: [decQuad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-96) · [LMX adapter: number.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3904) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b5dc7f8c8dc8a87).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3924)

  **Call shape [`decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3924):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  Source: [decQuad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-97) · [LMX adapter: number.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3904) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac8274b712698ae7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5630)

  **Call shape [`decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5630):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  Source: [decQuad.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-133) · [LMX adapter: number.lm2:5563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5563) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bba5e66210bf5b1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5648)

  **Call shape [`decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5648):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  Source: [decQuad.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-132) · [LMX adapter: number.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5635) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7a3af058ae375a9d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3974)

  **Call shape [`decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3974):**

  ```lm2
  number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decQuad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-98) · [LMX adapter: number.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3953) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_575d78feb4daf59f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3899)

  **Call shape [`decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3899):**

  ```lm2
  number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decQuad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-99) · [LMX adapter: number.lm2:3886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3886) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_418ecba25574ac32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3939)

  **Call shape [`decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3939):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  Source: [decQuad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-100) · [LMX adapter: number.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3928) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_82b8da62336bfa72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3948)

  **Call shape [`decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3948):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  Source: [decQuad.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-101) · [LMX adapter: number.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3928) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b7a12e2de3a5afd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5813)

  decNumber conversions

  **Call shape [`decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5813):**

  ```lm2
  number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal128.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-74)

  Source: [decimal128.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-72) · [LMX adapter: number.lm2:5802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5802) · [decimal128.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-73) · [LMX adapter: number.lm2:5802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5802)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_95431fe9de508da7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5797)

  String conversions

  **Call shape [`decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5797):**

  ```lm2
  number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal128.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-451)

  Source: [decimal128.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-67) · [LMX adapter: number.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5785) · [decimal128.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-68) · [LMX adapter: number.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5785)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c38a5d3b10539a7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4079)

  **Call shape [`decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4079):**

  ```lm2
  number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

  Source: [decimal128.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-70) · [LMX adapter: number.lm2:4072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4072) · [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b9586f949d78839a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4097)

  **Call shape [`decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4097):**

  ```lm2
  number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_91a0d1217b142049"></a>
  **LMX example · `decimal128ToNumber`**

  Save the address returned by `decimal128ToNumber` and check it before accessing the data.

  ```lm2
  address :@number\decimal\decnumber\decNumber number\decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal128.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-189)

  Source: [decimal128.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-75) · [LMX adapter: number.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4090) · [decimal128.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91a0d1217b142049).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4085)

  **Call shape [`decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4085):**

  ```lm2
  number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

  Source: [decimal128.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-69) · [LMX adapter: number.lm2:4072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4072) · [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e2f2e264928b8e15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5752)

  Utilities (binary argument(s) or result, extractors, etc.)

  **Call shape [`decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5752):**

  ```lm2
  number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decSingle.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-56) · [LMX adapter: number.lm2:5737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5737) · [decSingle.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-57) · [LMX adapter: number.lm2:5737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cf976dca26a472ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5722)

  **Call shape [`decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5722):**

  ```lm2
  number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decSingle.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-58) · [LMX adapter: number.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5709) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bcdf1cfccd7c656).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5732)

  **Call shape [`decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5732):**

  ```lm2
  number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decSingle.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-59) · [LMX adapter: number.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5709) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_602b65b8b50cf3a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5689)

  **Call shape [`decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5689):**

  ```lm2
  number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decSingle.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-60) · [LMX adapter: number.lm2:5679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5679) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ad0fd95341f5dd91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5766)

  **Call shape [`decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5766):**

  ```lm2
  number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

  Source: [decSingle.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-61) · [LMX adapter: number.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5757) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_03a60060eb3b26b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4067)

  **Call shape [`decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4067):**

  ```lm2
  number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decSingle.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-62) · [LMX adapter: number.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4059) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f93ff981eb41c900).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6224)

  **Call shape [`decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6224):**

  ```lm2
  number\decimal\decnumber\decSingleGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decSingle.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-63) · [LMX adapter: number.lm2:6219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6219) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8520f675cf5f8b55).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5704)

  **Call shape [`decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5704):**

  ```lm2
  number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decSingle.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-64) · [LMX adapter: number.lm2:5694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5694) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc20bf1a11dcc32e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5780)

  **Call shape [`decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5780):**

  ```lm2
  number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decSingle.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-65) · [LMX adapter: number.lm2:5771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5771) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19b6ab2c1f7a875d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3998)

  **Call shape [`decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3998):**

  ```lm2
  number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decSingle.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-66) · [LMX adapter: number.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3992) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0eb08595f8565dbe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4044)

  **Call shape [`decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4044):**

  ```lm2
  number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decSingle.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-67) · [LMX adapter: number.lm2:4033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4033) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0113dadab6370ce3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4010)

  **Call shape [`decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4010):**

  ```lm2
  number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decSingle.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-68) · [LMX adapter: number.lm2:4003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4003) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9559c02dfa211e84).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4054)

  **Call shape [`decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4054):**

  ```lm2
  number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decSingle.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-69) · [LMX adapter: number.lm2:4033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4033) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_079be26c5df97cb1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4016)

  **Call shape [`decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4016):**

  ```lm2
  number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decSingle.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-70) · [LMX adapter: number.lm2:4003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4003) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2263f3ddd7255a59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4028)

  **Call shape [`decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4028):**

  ```lm2
  number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

  Source: [decSingle.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-71) · [LMX adapter: number.lm2:4021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4021) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a112334e94791ebc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5858)

  decNumber conversions

  **Call shape [`decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5858):**

  ```lm2
  number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-74)

  Source: [decimal32.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-72) · [LMX adapter: number.lm2:5847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5847) · [decimal32.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-73) · [LMX adapter: number.lm2:5847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5847)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0efa4c72367f9cdb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5842)

  String conversions

  **Call shape [`decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5842):**

  ```lm2
  number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal32.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-378)

  Source: [decimal32.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-67) · [LMX adapter: number.lm2:5830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5830) · [decimal32.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-68) · [LMX adapter: number.lm2:5830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5830)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5a7e94343a976f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4109)

  **Call shape [`decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4109):**

  ```lm2
  number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

  Source: [decimal32.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-70) · [LMX adapter: number.lm2:4102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4102) · [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a14a53fe85953cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4127)

  **Call shape [`decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4127):**

  ```lm2
  number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_8efa091a8ee2e453"></a>
  **LMX example · `decimal32ToNumber`**

  Save the address returned by `decimal32ToNumber` and check it before accessing the data.

  ```lm2
  address :@number\decimal\decnumber\decNumber number\decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal32.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-179)

  Source: [decimal32.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-75) · [LMX adapter: number.lm2:4120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4120) · [decimal32.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8efa091a8ee2e453).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4115)

  **Call shape [`decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4115):**

  ```lm2
  number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

  Source: [decimal32.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-69) · [LMX adapter: number.lm2:4102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4102) · [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c2831c7d932e9b11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
