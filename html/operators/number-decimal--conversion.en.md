# Conversion and formatting

Conversion and formatting — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number.decimal`.

Choose source and destination representations: text, an integer, an encoded decimal format or a value with configurable precision. Output-buffer size and rounding context belong to the selected conversion.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3612) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6860) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Context whose rounding mode or status is read/modified. |
| `arg2` | New rounding mode, status flags or their text name, as specified by `Set*`. |

- [`number.decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6285)

  **Call shape [`decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6285):**

  ```lm2
  number.decimal\decnumber\decContextGetRounding(input_arg1)
  ```

  **C implementation:** [decContext.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-137)

  Source: [decContext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-239) · [LMX adapter: number.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6280) · [decContext.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5e2cb9251bf7022).

  <a id="reading-method-capi_d5e2cb9251bf7022"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6294)

  **Call shape [`decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6294):**

  ```lm2
  number.decimal\decnumber\decContextGetStatus(input_arg1)
  ```

  **C implementation:** [decContext.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-149)

  Source: [decContext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-240) · [LMX adapter: number.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289) · [decContext.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_674e4e21cf941e37).

  <a id="reading-method-capi_674e4e21cf941e37"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4186)

  **Call shape [`decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4186):**

  ```lm2
  number.decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-195)

  Source: [decContext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-243) · [LMX adapter: number.lm2:4179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4179) · [decContext.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6fe45db96b355dd1).

  <a id="reading-method-capi_6fe45db96b355dd1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4221)

  **Call shape [`decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4221):**

  ```lm2
  number.decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

  Source: [decContext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-244) · [LMX adapter: number.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4204) · [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91c6a5d7ad010199).

  <a id="reading-method-capi_91c6a5d7ad010199"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4168)

  **Call shape [`decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4168):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-230)

  Source: [decContext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-245) · [LMX adapter: number.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4161) · [decContext.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a5387950c4e0e44a).

  <a id="reading-method-capi_a5387950c4e0e44a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4174)

  **Call shape [`decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4174):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-281)

  Source: [decContext.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-246) · [LMX adapter: number.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4161) · [decContext.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d2bb62770d6c37c6).

  <a id="reading-method-capi_d2bb62770d6c37c6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4229)

  **Call shape [`decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4229):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

  Source: [decContext.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-247) · [LMX adapter: number.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4204) · [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a94f002b7163f6e).

  <a id="reading-method-capi_1a94f002b7163f6e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5965)

  **Call shape [`decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5965):**

  ```lm2
  number.decimal\decnumber\decContextStatusToString(input_arg1)
  ```

  **C implementation:** [decContext.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-339)

  Source: [decContext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-248) · [LMX adapter: number.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5960) · [decContext.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c71bc50fc8d7dca2).

  <a id="reading-method-capi_c71bc50fc8d7dca2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6361)

  **Call shape [`decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6361):**

  ```lm2
  number.decimal\decnumber\decContextTestEndian(input_arg1)
  ```

  <a id="worked-capi_ccd6f7c45cce979e"></a>
  **LMX example · `decContextTestEndian`**

  Compare the result of `decContextTestEndian` with a reference value `expected` of the same type.

  ```lm2
  observed :int32_t number.decimal\decnumber\decContextTestEndian(inputUint8T1)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

  Source: [decContext.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-249) · [LMX adapter: number.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6356) · [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ccd6f7c45cce979e).

  <a id="reading-method-capi_ccd6f7c45cce979e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number.decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5985)

  **Call shape [`decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5985):**

  ```lm2
  number.decimal\decnumber\decDoubleClassString(input_arg1)
  ```

  **C implementation:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

  Source: [decDouble.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-129) · [LMX adapter: number.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5980) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_58a8fdece990688d).

  <a id="reading-method-capi_58a8fdece990688d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4352)

  Utilities and conversions, extractors, etc.)

  **Call shape [`decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4352):**

  ```lm2
  number.decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decDouble.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-58) · [LMX adapter: number.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4337) · [decDouble.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-59) · [LMX adapter: number.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_524743201b16b06f).

  <a id="reading-method-capi_524743201b16b06f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4304)

  **Call shape [`decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4304):**

  ```lm2
  number.decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  Source: [decDouble.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-60) · [LMX adapter: number.lm2:4297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4297) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36cf41fa25818e0f).

  <a id="reading-method-capi_36cf41fa25818e0f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4322)

  **Call shape [`decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4322):**

  ```lm2
  number.decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decDouble.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-61) · [LMX adapter: number.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4309) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_af51c4a249ca3684).

  <a id="reading-method-capi_af51c4a249ca3684"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4332)

  **Call shape [`decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4332):**

  ```lm2
  number.decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decDouble.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-62) · [LMX adapter: number.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4309) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_26f5079771c4c267).

  <a id="reading-method-capi_26f5079771c4c267"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4277)

  **Call shape [`decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4277):**

  ```lm2
  number.decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decDouble.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-63) · [LMX adapter: number.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4267) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d435912bf867284d).

  <a id="reading-method-capi_d435912bf867284d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4736)

  **Call shape [`decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4736):**

  ```lm2
  number.decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  Source: [decDouble.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-64) · [LMX adapter: number.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4729) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5119b9490698e524).

  <a id="reading-method-capi_5119b9490698e524"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4710)

  **Call shape [`decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4710):**

  ```lm2
  number.decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

  Source: [decDouble.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-65) · [LMX adapter: number.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4701) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3616e30f80687432).

  <a id="reading-method-capi_3616e30f80687432"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3789)

  **Call shape [`decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3789):**

  ```lm2
  number.decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decDouble.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-66) · [LMX adapter: number.lm2:3781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3781) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8cc4a09f027a89d9).

  <a id="reading-method-capi_8cc4a09f027a89d9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6004)

  **Call shape [`decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6004):**

  ```lm2
  number.decimal\decnumber\decDoubleGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decDouble.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-67) · [LMX adapter: number.lm2:5999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5999) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e3e66e0357ed90f).

  <a id="reading-method-capi_4e3e66e0357ed90f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4292)

  **Call shape [`decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4292):**

  ```lm2
  number.decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decDouble.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-68) · [LMX adapter: number.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4282) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_021b94c1761dfde4).

  <a id="reading-method-capi_021b94c1761dfde4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4724)

  **Call shape [`decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4724):**

  ```lm2
  number.decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decDouble.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-69) · [LMX adapter: number.lm2:4715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4715) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e40b02f1737c3cf6).

  <a id="reading-method-capi_e40b02f1737c3cf6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3671)

  **Call shape [`decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3671):**

  ```lm2
  number.decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decDouble.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-70) · [LMX adapter: number.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3665) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_109c66eb999af4c4).

  <a id="reading-method-capi_109c66eb999af4c4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3766)

  **Call shape [`decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3766):**

  ```lm2
  number.decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decDouble.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-71) · [LMX adapter: number.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3755) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_290e0a6c1e585755).

  <a id="reading-method-capi_290e0a6c1e585755"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3683)

  **Call shape [`decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3683):**

  ```lm2
  number.decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decDouble.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-72) · [LMX adapter: number.lm2:3676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3676) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a82adc9ec62aa01).

  <a id="reading-method-capi_6a82adc9ec62aa01"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3705)

  **Call shape [`decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3705):**

  ```lm2
  number.decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  Source: [decDouble.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-73) · [LMX adapter: number.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3694) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2fb30dd9fa691868).

  <a id="reading-method-capi_2fb30dd9fa691868"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3714)

  **Call shape [`decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3714):**

  ```lm2
  number.decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  Source: [decDouble.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-74) · [LMX adapter: number.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3694) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cde5c427736c1c1b).

  <a id="reading-method-capi_cde5c427736c1c1b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4678)

  **Call shape [`decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4678):**

  ```lm2
  number.decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  Source: [decDouble.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-111) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cfc16077f99843a7).

  <a id="reading-method-capi_cfc16077f99843a7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4696)

  **Call shape [`decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4696):**

  ```lm2
  number.decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  Source: [decDouble.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-110) · [LMX adapter: number.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4683) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_233eabadce4a6f8e).

  <a id="reading-method-capi_233eabadce4a6f8e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3776)

  **Call shape [`decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3776):**

  ```lm2
  number.decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decDouble.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-75) · [LMX adapter: number.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3755) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_61af29be22baee9a).

  <a id="reading-method-capi_61af29be22baee9a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3689)

  **Call shape [`decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3689):**

  ```lm2
  number.decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decDouble.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-76) · [LMX adapter: number.lm2:3676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3676) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4e935c1108fb259f).

  <a id="reading-method-capi_4e935c1108fb259f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3729)

  **Call shape [`decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3729):**

  ```lm2
  number.decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  Source: [decDouble.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-77) · [LMX adapter: number.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3718) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b4240de2602d6544).

  <a id="reading-method-capi_b4240de2602d6544"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3738)

  **Call shape [`decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3738):**

  ```lm2
  number.decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  Source: [decDouble.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-78) · [LMX adapter: number.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3718) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c92702c116dc820c).

  <a id="reading-method-capi_c92702c116dc820c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3750)

  **Call shape [`decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3750):**

  ```lm2
  number.decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

  Source: [decDouble.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-79) · [LMX adapter: number.lm2:3743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3743) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91b2d0614845c9f9).

  <a id="reading-method-capi_91b2d0614845c9f9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5902)

  decNumber conversions

  **Call shape [`decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5902):**

  ```lm2
  number.decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-80)

  Source: [decimal64.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-74) · [LMX adapter: number.lm2:5891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5891) · [decimal64.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-75) · [LMX adapter: number.lm2:5891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4aafd1953b532f3b).

  <a id="reading-method-capi_4aafd1953b532f3b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5886)

  String conversions

  **Call shape [`decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5886):**

  ```lm2
  number.decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal64.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-439)

  Source: [decimal64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-69) · [LMX adapter: number.lm2:5874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5874) · [decimal64.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-70) · [LMX adapter: number.lm2:5874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9dbe4699655c028c).

  <a id="reading-method-capi_9dbe4699655c028c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4138)

  **Call shape [`decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4138):**

  ```lm2
  number.decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

  Source: [decimal64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-72) · [LMX adapter: number.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4131) · [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bcceacd8f4e689f9).

  <a id="reading-method-capi_bcceacd8f4e689f9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4156)

  **Call shape [`decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4156):**

  ```lm2
  number.decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2a15a16da9f5038a"></a>
  **LMX example · `decimal64ToNumber`**

  Save the address returned by `decimal64ToNumber` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal64.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-206)

  Source: [decimal64.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-77) · [LMX adapter: number.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4149) · [decimal64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2a15a16da9f5038a).

  <a id="reading-method-capi_2a15a16da9f5038a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4144)

  **Call shape [`decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4144):**

  ```lm2
  number.decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

  Source: [decimal64.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-71) · [LMX adapter: number.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4131) · [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f18520962ce3fbbc).

  <a id="reading-method-capi_f18520962ce3fbbc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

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

- [`number.decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3631)

  **Call shape [`decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3631):**

  ```lm2
  number.decimal\decnumber\decNumberClassToString(input_arg1)
  ```

  **C implementation:** [decNumber.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3325)

  Source: [decNumber.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-152) · [LMX adapter: number.lm2:3626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3626) · [decNumber.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bd038f274daf88e).

  <a id="reading-method-capi_2bd038f274daf88e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4779)

  Conversions

  **Call shape [`decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4779):**

  ```lm2
  number.decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-334)

  Source: [decNumber.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-98) · [LMX adapter: number.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4771) · [decNumber.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-99) · [LMX adapter: number.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a11de71ff6110661).

  <a id="reading-method-capi_a11de71ff6110661"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4752)

  **Call shape [`decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4752):**

  ```lm2
  number.decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-478)

  Source: [decNumber.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-101) · [LMX adapter: number.lm2:4741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4741) · [decNumber.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-462)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cd925b4b9fb536c1).

  <a id="reading-method-capi_cd925b4b9fb536c1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5213)

  **Call shape [`decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5213):**

  ```lm2
  number.decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

  Source: [decNumber.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-100) · [LMX adapter: number.lm2:5206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5206) · [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_085f6cd256db992e).

  <a id="reading-method-capi_085f6cd256db992e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3869)

  **Call shape [`decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3869):**

  ```lm2
  number.decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

  Source: [decNumber.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-106) · [LMX adapter: number.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3862) · [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_59ebd4d203e4d590).

  <a id="reading-method-capi_59ebd4d203e4d590"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4766)

  **Call shape [`decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4766):**

  ```lm2
  number.decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

  Source: [decNumber.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-107) · [LMX adapter: number.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4757) · [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7618bd67b05fd75a).

  <a id="reading-method-capi_7618bd67b05fd75a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3801)

  **Call shape [`decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3801):**

  ```lm2
  number.decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

  Source: [decNumber.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-103) · [LMX adapter: number.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3794) · [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_808fa7a4ed45747b).

  <a id="reading-method-capi_808fa7a4ed45747b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3845)

  **Call shape [`decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3845):**

  ```lm2
  number.decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

  Source: [decNumber.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-105) · [LMX adapter: number.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3824) · [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_950d09c9247538d6).

  <a id="reading-method-capi_950d09c9247538d6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5193)

  **Call shape [`decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5193):**

  ```lm2
  number.decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3176)

  Source: [decNumber.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-146) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b2f0ce86c8ecfa2).

  <a id="reading-method-capi_7b2f0ce86c8ecfa2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5201)

  **Call shape [`decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5201):**

  ```lm2
  number.decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

  Source: [decNumber.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-147) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7baff53195532044).

  <a id="reading-method-capi_7baff53195532044"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3807)

  **Call shape [`decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3807):**

  ```lm2
  number.decimal\decnumber\decNumberToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

  Source: [decNumber.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-102) · [LMX adapter: number.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3794) · [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e6d2118bf042bb2e).

  <a id="reading-method-capi_e6d2118bf042bb2e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3857)

  **Call shape [`decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3857):**

  ```lm2
  number.decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

  Source: [decNumber.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-104) · [LMX adapter: number.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3849) · [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b25980f4583e47c0).

  <a id="reading-method-capi_b25980f4583e47c0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5931)

  Conversions

  **Call shape [`decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5931):**

  ```lm2
  number.decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decPacked.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-59)

  Source: [decPacked.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-46) · [LMX adapter: number.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5919) · [decPacked.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-47) · [LMX adapter: number.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_695c0b8d0368871a).

  <a id="reading-method-capi_695c0b8d0368871a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3648)

  **Call shape [`decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3648):**

  ```lm2
  number.decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

  Source: [decPacked.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-49) · [LMX adapter: number.lm2:3636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3636) · [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f60686a060749105).

  <a id="reading-method-capi_f60686a060749105"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3660)

  Private generic (utility) routine

  **Call shape [`decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3660):**

  ```lm2
  number.decimal\decnumber\decShowNum(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1784)

  Source: [decNumberLocal.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-352) · [LMX adapter: number.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3653) · [decNumberLocal.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-354) · [LMX adapter: number.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_39c38906bbbe35dd).

  <a id="reading-method-capi_39c38906bbbe35dd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10707)

  **Call shape [`mpd_as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10707):**

  ```lm2
  number.decimal\mpdecimal\as_uint128_triple(input_a)
  ```

  **C implementation:** [mpdecimal.c:9140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-9140)

  Source: [mpdecimal.h.in:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-346) · [LMX adapter: number.lm2:10701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10701) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a40066e5124980e8).

  <a id="reading-method-capi_a40066e5124980e8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10526)

  coefficient size needed to store 'digits'

  **Call shape [`mpd_digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10526):**

  ```lm2
  number.decimal\mpdecimal\digits_to_size(input_digits)
  ```

  <a id="worked-capi_d2ebf9001f6855f8"></a>
  **LMX example · `mpd_digits_to_size`**

  Collect the inputs of `digits_to_size` in one method description.

  ```lm2
  ReadDigitsToSize:
      digits :number.decimal\mpdecimal\mpd_ssize_t
      return: number.decimal\mpdecimal\mpd_ssize_t
      run:
          return: number.decimal\mpdecimal\digits_to_size(digits)
  ```

  Calling `run` yields a `mpd_ssize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Coefficient size needed to store 'digits'

  </details>

  **C implementation:** [mpdecimal.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-247)

  Source: [mpdecimal.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-245) · [mpdecimal.h.in:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-687) · [LMX adapter: number.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d2ebf9001f6855f8).

  <a id="reading-method-capi_d2ebf9001f6855f8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L10415)

  **Call shape [`mpd_export_u16`](../../docs/core_catalog/bindings/number.lm2#L10415):**

  ```lm2
  number.decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **C implementation:** [mpsignal.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-66)

  Source: [mpdecimal.h.in:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-553) · [LMX adapter: number.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10399) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13ce664c69c3655c).

  <a id="reading-method-capi_13ce664c69c3655c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L10460)

  **Call shape [`mpd_export_u32`](../../docs/core_catalog/bindings/number.lm2#L10460):**

  ```lm2
  number.decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **C implementation:** [mpsignal.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-77)

  Source: [mpdecimal.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-554) · [LMX adapter: number.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10444) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10444)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6a144a1d01f65d62).

  <a id="reading-method-capi_6a144a1d01f65d62"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\format`](../../docs/core_catalog/bindings/number.lm2#L6972)

  Signaling wrappers for the quiet functions in mpdecimal.c.

  **Call shape [`mpd_format`](../../docs/core_catalog/bindings/number.lm2#L6972):**

  ```lm2
  number.decimal\mpdecimal\format(input_dec input_fmt input_ctx)
  ```

  **C implementation:** [mpsignal.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-38)

  Source: [mpsignal.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-34) · [mpdecimal.h.in:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-550) · [LMX adapter: number.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6960)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7b783662234827b7).

  <a id="reading-method-capi_7b783662234827b7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L6872)

  output to a file

  **Call shape [`mpd_fprint`](../../docs/core_catalog/bindings/number.lm2#L6872):**

  ```lm2
  number.decimal\mpdecimal\fprint(input_file input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following two functions are mainly intended for debugging.

  </details>

  **C implementation:** [io.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1583)

  Source: [io.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1581) · [mpdecimal.h.in:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-385) · [LMX adapter: number.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d38f4f547251826e).

  <a id="reading-method-capi_d38f4f547251826e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10116)

  **Call shape [`mpd_from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10116):**

  ```lm2
  number.decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
  ```

  **C implementation:** [mpdecimal.c:8916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8916)

  Source: [mpdecimal.h.in:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-345) · [LMX adapter: number.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10104) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1bbb20a34c40ade4).

  <a id="reading-method-capi_1bbb20a34c40ade4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L7100)

  **Call shape [`mpd_get_i32`](../../docs/core_catalog/bindings/number.lm2#L7100):**

  ```lm2
  number.decimal\mpdecimal\get_i32(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

  Source: [mpdecimal.h.in:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-575) · [LMX adapter: number.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7091) · [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_435e1aecebe478d0).

  <a id="reading-method-capi_435e1aecebe478d0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L7113)

  **Call shape [`mpd_get_i64`](../../docs/core_catalog/bindings/number.lm2#L7113):**

  ```lm2
  number.decimal\mpdecimal\get_i64(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

  Source: [mpdecimal.h.in:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-578) · [LMX adapter: number.lm2:7104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7104) · [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0afad6e2901594f6).

  <a id="reading-method-capi_0afad6e2901594f6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7127)

  convert mpd to signed integer

  **Call shape [`mpd_get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7127):**

  ```lm2
  number.decimal\mpdecimal\get_ssize(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-243)

  Source: [mpsignal.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-241) · [mpdecimal.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-572) · [LMX adapter: number.lm2:7117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5242fb07e1bc2329).

  <a id="reading-method-capi_5242fb07e1bc2329"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L7162)

  **Call shape [`mpd_get_u32`](../../docs/core_catalog/bindings/number.lm2#L7162):**

  ```lm2
  number.decimal\mpdecimal\get_u32(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

  Source: [mpdecimal.h.in:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-576) · [LMX adapter: number.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7153) · [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b6b75c11601fb0b).

  <a id="reading-method-capi_5b6b75c11601fb0b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L7175)

  **Call shape [`mpd_get_u64`](../../docs/core_catalog/bindings/number.lm2#L7175):**

  ```lm2
  number.decimal\mpdecimal\get_u64(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

  Source: [mpdecimal.h.in:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-579) · [LMX adapter: number.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7166) · [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_712d27a88a56aeaa).

  <a id="reading-method-capi_712d27a88a56aeaa"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L7149)

  **Call shape [`mpd_get_uint`](../../docs/core_catalog/bindings/number.lm2#L7149):**

  ```lm2
  number.decimal\mpdecimal\get_uint(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

  Source: [mpdecimal.h.in:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-573) · [LMX adapter: number.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7131) · [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_70c1fc322c4abf05).

  <a id="reading-method-capi_70c1fc322c4abf05"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L10632)

  **Call shape [`mpd_getclamp`](../../docs/core_catalog/bindings/number.lm2#L10632):**

  ```lm2
  number.decimal\mpdecimal\getclamp(input_ctx)
  ```

  **C implementation:** [context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-184)

  Source: [mpdecimal.h.in:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-282) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13172771ffe6e2ab).

  <a id="reading-method-capi_13172771ffe6e2ab"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L10638)

  **Call shape [`mpd_getcr`](../../docs/core_catalog/bindings/number.lm2#L10638):**

  ```lm2
  number.decimal\mpdecimal\getcr(input_ctx)
  ```

  **C implementation:** [context.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-190)

  Source: [mpdecimal.h.in:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-283) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_145070c7718f46fe).

  <a id="reading-method-capi_145070c7718f46fe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L10668)

  **Call shape [`mpd_getemax`](../../docs/core_catalog/bindings/number.lm2#L10668):**

  ```lm2
  number.decimal\mpdecimal\getemax(input_ctx)
  ```

  **C implementation:** [context.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-154)

  Source: [mpdecimal.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-277) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6fedd5139b965241).

  <a id="reading-method-capi_6fedd5139b965241"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L10674)

  **Call shape [`mpd_getemin`](../../docs/core_catalog/bindings/number.lm2#L10674):**

  ```lm2
  number.decimal\mpdecimal\getemin(input_ctx)
  ```

  **C implementation:** [context.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-160)

  Source: [mpdecimal.h.in:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-278) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a1f18758f1a2cb7).

  <a id="reading-method-capi_4a1f18758f1a2cb7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L10680)

  **Call shape [`mpd_getprec`](../../docs/core_catalog/bindings/number.lm2#L10680):**

  ```lm2
  number.decimal\mpdecimal\getprec(input_ctx)
  ```

  **C implementation:** [context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-148)

  Source: [mpdecimal.h.in:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-276) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08b7c7e3c17d284b).

  <a id="reading-method-capi_08b7c7e3c17d284b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L10644)

  **Call shape [`mpd_getround`](../../docs/core_catalog/bindings/number.lm2#L10644):**

  ```lm2
  number.decimal\mpdecimal\getround(input_ctx)
  ```

  **C implementation:** [context.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-166)

  Source: [mpdecimal.h.in:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-279) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10626)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7c729c39c08813ba).

  <a id="reading-method-capi_7c729c39c08813ba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L10690)

  **Call shape [`mpd_getstatus`](../../docs/core_catalog/bindings/number.lm2#L10690):**

  ```lm2
  number.decimal\mpdecimal\getstatus(input_ctx)
  ```

  **C implementation:** [context.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-178)

  Source: [mpdecimal.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-281) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10684) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff82cbb5d5755068).

  <a id="reading-method-capi_ff82cbb5d5755068"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L10696)

  **Call shape [`mpd_gettraps`](../../docs/core_catalog/bindings/number.lm2#L10696):**

  ```lm2
  number.decimal\mpdecimal\gettraps(input_ctx)
  ```

  **C implementation:** [context.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-172)

  Source: [mpdecimal.h.in:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-280) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10684) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_529227235a96e38d).

  <a id="reading-method-capi_529227235a96e38d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L7522)

  **Call shape [`mpd_import_u16`](../../docs/core_catalog/bindings/number.lm2#L7522):**

  ```lm2
  number.decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **C implementation:** [mpsignal.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-48)

  Source: [mpdecimal.h.in:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-551) · [LMX adapter: number.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7506) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7506)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_08e799d296751bd7).

  <a id="reading-method-capi_08e799d296751bd7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L7569)

  **Call shape [`mpd_import_u32`](../../docs/core_catalog/bindings/number.lm2#L7569):**

  ```lm2
  number.decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **C implementation:** [mpsignal.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-57)

  Source: [mpdecimal.h.in:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-552) · [LMX adapter: number.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7553) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7553)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eccd2c01e9a87a8f).

  <a id="reading-method-capi_eccd2c01e9a87a8f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6920)

  print conditions to buffer, in list form

  **Call shape [`mpd_lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6920):**

  ```lm2
  number.decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
  ```

  **C implementation:** [io.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1503)

  Source: [io.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1501) · [mpdecimal.h.in:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-382) · [LMX adapter: number.lm2:6908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6908)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e760e0d7a553359f).

  <a id="reading-method-capi_e760e0d7a553359f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6936)

  print signals to buffer, in list form

  **Call shape [`mpd_lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6936):**

  ```lm2
  number.decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
  ```

  **C implementation:** [io.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1539)

  Source: [io.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1537) · [mpdecimal.h.in:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-383) · [LMX adapter: number.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6924)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_36313788b7d65c73).

  <a id="reading-method-capi_36313788b7d65c73"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7422)

  **Call shape [`mpd_parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7422):**

  ```lm2
  number.decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
  ```

  **C implementation:** [io.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-790)

  Source: [mpdecimal.h.in:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-373) · [LMX adapter: number.lm2:7412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7412) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:7412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a808ad21e2c84351).

  <a id="reading-method-capi_a808ad21e2c84351"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\print`](../../docs/core_catalog/bindings/number.lm2#L10963)

  **Call shape [`mpd_print`](../../docs/core_catalog/bindings/number.lm2#L10963):**

  ```lm2
  number.decimal\mpdecimal\print(input_dec)
  ```

  **C implementation:** [io.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1598)

  Source: [mpdecimal.h.in:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-387) · [LMX adapter: number.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10958) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10958)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8aadd68b829eada2).

  <a id="reading-method-capi_8aadd68b829eada2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10439)

  Convert an integer mpd_t to a multiprecision integer with base <= 2**16. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape [`mpd_qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10439):**

  ```lm2
  number.decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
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

  Source: [mpdecimal.c:8506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8506) · [mpdecimal.h.in:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-540) · [LMX adapter: number.lm2:10420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9647db99b3d1b28f).

  <a id="reading-method-capi_9647db99b3d1b28f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10484)

  Convert an integer mpd_t to a multiprecision integer with base<=UINT32_MAX. The least significant word of the result is (*rdata)[0].

  **Result:** In case of success, the exact length of rdata, SIZE_MAX
  otherwise.

  **Call shape [`mpd_qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10484):**

  ```lm2
  number.decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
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

  Source: [mpdecimal.c:8585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8585) · [mpdecimal.h.in:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-542) · [LMX adapter: number.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0805eaa8914e5267).

  <a id="reading-method-capi_0805eaa8914e5267"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L6955)

  **Call shape [`mpd_qformat`](../../docs/core_catalog/bindings/number.lm2#L6955):**

  ```lm2
  number.decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
  ```

  **C implementation:** [io.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1413)

  Source: [mpdecimal.h.in:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-375) · [LMX adapter: number.lm2:6941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6941) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:6941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6941)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9debdd19922f91b2).

  <a id="reading-method-capi_9debdd19922f91b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7053)

  Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

  **Call shape [`mpd_qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7053):**

  ```lm2
  number.decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
  ```

  **C implementation:** [io.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1256)

  Source: [io.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1250) · [mpdecimal.h.in:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-374) · [LMX adapter: number.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7036)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_decd3c79bbfa1a25).

  <a id="reading-method-capi_decd3c79bbfa1a25"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7190)

  quietly get an int32_t from a decimal

  **Call shape [`mpd_qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7190):**

  ```lm2
  number.decimal\mpdecimal\qget_i32(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1557) · [mpdecimal.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1605)

  Source: [mpdecimal.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1555) · [mpdecimal.h.in:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-424) · [LMX adapter: number.lm2:7180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e35051f12bc7545).

  <a id="reading-method-capi_9e35051f12bc7545"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7204)

  quietly get an int64_t from a decimal

  **Call shape [`mpd_qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7204):**

  ```lm2
  number.decimal\mpdecimal\qget_i64(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1531) · [mpdecimal.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1587)

  Source: [mpdecimal.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1529) · [mpdecimal.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-427) · [LMX adapter: number.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_41254ebc3e87e90a).

  <a id="reading-method-capi_41254ebc3e87e90a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7218)

  quietly get a C integer type from an mpd_t

  **Call shape [`mpd_qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7218):**

  ```lm2
  number.decimal\mpdecimal\qget_ssize(input_dec input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly get an mpd_ssize_t from a decimal

  </details>

  **C implementation:** [mpdecimal.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1412)

  Source: [mpdecimal.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1410) · [mpdecimal.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-419) · [LMX adapter: number.lm2:7208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17241ea38e45538a).

  <a id="reading-method-capi_17241ea38e45538a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7255)

  quietly get a uint32_t from a decimal

  **Call shape [`mpd_qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7255):**

  ```lm2
  number.decimal\mpdecimal\qget_u32(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1538) · [mpdecimal.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1598)

  Source: [mpdecimal.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1536) · [mpdecimal.h.in:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-425) · [LMX adapter: number.lm2:7245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_dc79ed094fd93a9a).

  <a id="reading-method-capi_dc79ed094fd93a9a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7269)

  quietly get a uint64_t from a decimal

  **Call shape [`mpd_qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7269):**

  ```lm2
  number.decimal\mpdecimal\qget_u64(input_dec input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1524) · [mpdecimal.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1577)

  Source: [mpdecimal.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1522) · [mpdecimal.h.in:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-428) · [LMX adapter: number.lm2:7259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e1fc065c9085093b).

  <a id="reading-method-capi_e1fc065c9085093b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7241)

  Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

  **Call shape [`mpd_qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7241):**

  ```lm2
  number.decimal\mpdecimal\qget_uint(input_dec input_status)
  ```

  **C implementation:** [mpdecimal.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1398)

  Source: [mpdecimal.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1390) · [mpdecimal.h.in:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-421) · [LMX adapter: number.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d90f35955c7ddbdf).

  <a id="reading-method-capi_d90f35955c7ddbdf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7501)

  Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape [`mpd_qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7501):**

  ```lm2
  number.decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:8684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8684)

  Source: [mpdecimal.c:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8679) · [mpdecimal.h.in:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-534) · [LMX adapter: number.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_28e1cc46235459ac).

  <a id="reading-method-capi_28e1cc46235459ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7548)

  Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

  **Call shape [`mpd_qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7548):**

  ```lm2
  number.decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:8738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8738)

  Source: [mpdecimal.c:8733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8733) · [mpdecimal.h.in:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-537) · [LMX adapter: number.lm2:7527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2d674b5c4eb091cc).

  <a id="reading-method-capi_2d674b5c4eb091cc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8792)

  **Call shape [`mpd_qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8792):**

  ```lm2
  number.decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

  Source: [mpdecimal.h.in:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-469) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8612) · [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6ac06cb7ec3cc9c9).

  <a id="reading-method-capi_6ac06cb7ec3cc9c9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8804)

  **Call shape [`mpd_qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8804):**

  ```lm2
  number.decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

  Source: [mpdecimal.h.in:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-468) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8612) · [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8956a9c8b7048a50).

  <a id="reading-method-capi_8956a9c8b7048a50"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7588)

  quietly set a decimal from an int32_t

  **Call shape [`mpd_qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7588):**

  ```lm2
  number.decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1183)

  Source: [mpdecimal.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1181) · [mpdecimal.h.in:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-403) · [LMX adapter: number.lm2:7574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7574)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_30a11435d6e09686).

  <a id="reading-method-capi_30a11435d6e09686"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7645)

  quietly set a decimal from an int64_t

  **Call shape [`mpd_qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7645):**

  ```lm2
  number.decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1262)

  Source: [mpdecimal.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1260) · [mpdecimal.h.in:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-407) · [LMX adapter: number.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e90730f1fcd7cc7e).

  <a id="reading-method-capi_e90730f1fcd7cc7e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7699)

  quietly set a decimal from an int64_t, use a maxcontext for conversion

  **Call shape [`mpd_qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7699):**

  ```lm2
  number.decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1274)

  Source: [mpdecimal.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1272) · [mpdecimal.h.in:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-409) · [LMX adapter: number.lm2:7688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c79286b082b0cf21).

  <a id="reading-method-capi_c79286b082b0cf21"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7733)

  quietly assign a C integer type to an mpd_t

  **Call shape [`mpd_qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7733):**

  ```lm2
  number.decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly set a decimal from an mpd_ssize_t

  </details>

  **C implementation:** [mpdecimal.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1165)

  Source: [mpdecimal.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1163) · [mpdecimal.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-401) · [LMX adapter: number.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a477bc711ace37b5).

  <a id="reading-method-capi_a477bc711ace37b5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7442)

  assignment from a string

  **Call shape [`mpd_qset_string`](../../docs/core_catalog/bindings/number.lm2#L7442):**

  ```lm2
  number.decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert a character string to a decimal

  </details>

  **C implementation:** [io.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-198)

  Source: [io.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-196) · [mpdecimal.h.in:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-389) · [LMX adapter: number.lm2:7427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b790c46b3c00b5e5).

  <a id="reading-method-capi_b790c46b3c00b5e5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7475)

  convert a character string to a decimal, use a maxcontext for conversion

  **Call shape [`mpd_qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7475):**

  ```lm2
  number.decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
  ```

  **C implementation:** [io.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-330)

  Source: [io.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-328) · [mpdecimal.h.in:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-391) · [LMX adapter: number.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c6a984297435eba).

  <a id="reading-method-capi_9c6a984297435eba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10192)

  quietly set a decimal from a uint32_t

  **Call shape [`mpd_qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10192):**

  ```lm2
  number.decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1191)

  Source: [mpdecimal.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1189) · [mpdecimal.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-405) · [LMX adapter: number.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac12e26543937568).

  <a id="reading-method-capi_ac12e26543937568"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10266)

  quietly set a decimal from a uint64_t

  **Call shape [`mpd_qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10266):**

  ```lm2
  number.decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1295)

  Source: [mpdecimal.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1293) · [mpdecimal.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-408) · [LMX adapter: number.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_beabe232dc00a5ce).

  <a id="reading-method-capi_beabe232dc00a5ce"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10320)

  quietly set a decimal from a uint64_t, use a maxcontext for conversion

  **Call shape [`mpd_qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10320):**

  ```lm2
  number.decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1307)

  Source: [mpdecimal.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1305) · [mpdecimal.h.in:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-410) · [LMX adapter: number.lm2:10309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b38e775e5300a3e0).

  <a id="reading-method-capi_b38e775e5300a3e0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7859)

  quietly set a decimal from an mpd_uint_t

  **Call shape [`mpd_qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7859):**

  ```lm2
  number.decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1174)

  Source: [mpdecimal.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1172) · [mpdecimal.h.in:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-404) · [LMX adapter: number.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9e47ba39072b00e2).

  <a id="reading-method-capi_9e47ba39072b00e2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7308)

  **Call shape [`mpd_qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7308):**

  ```lm2
  number.decimal\mpdecimal\qsetclamp(input_ctx input_c)
  ```

  **C implementation:** [context.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-257)

  Source: [mpdecimal.h.in:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-291) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7bc1d0ca456c40b5).

  <a id="reading-method-capi_7bc1d0ca456c40b5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7315)

  **Call shape [`mpd_qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7315):**

  ```lm2
  number.decimal\mpdecimal\qsetcr(input_ctx input_c)
  ```

  **C implementation:** [context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-267)

  Source: [mpdecimal.h.in:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-292) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b3defecdc90d59ac).

  <a id="reading-method-capi_b3defecdc90d59ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7340)

  **Call shape [`mpd_qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7340):**

  ```lm2
  number.decimal\mpdecimal\qsetemax(input_ctx input_emax)
  ```

  **C implementation:** [context.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-207)

  Source: [mpdecimal.h.in:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-286) · [LMX adapter: number.lm2:7332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7332) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_badf01ca7f5be8f3).

  <a id="reading-method-capi_badf01ca7f5be8f3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7352)

  **Call shape [`mpd_qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7352):**

  ```lm2
  number.decimal\mpdecimal\qsetemin(input_ctx input_emin)
  ```

  **C implementation:** [context.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-217)

  Source: [mpdecimal.h.in:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-287) · [LMX adapter: number.lm2:7344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7344) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0dfc82c6c596b814).

  <a id="reading-method-capi_0dfc82c6c596b814"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7364)

  **Call shape [`mpd_qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7364):**

  ```lm2
  number.decimal\mpdecimal\qsetprec(input_ctx input_prec)
  ```

  **C implementation:** [context.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-197)

  Source: [mpdecimal.h.in:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-285) · [LMX adapter: number.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7356) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5629f1f936262237).

  <a id="reading-method-capi_5629f1f936262237"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7327)

  **Call shape [`mpd_qsetround`](../../docs/core_catalog/bindings/number.lm2#L7327):**

  ```lm2
  number.decimal\mpdecimal\qsetround(input_ctx input_newround)
  ```

  **C implementation:** [context.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-227)

  Source: [mpdecimal.h.in:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-288) · [LMX adapter: number.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7319) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb307872f0d6af7).

  <a id="reading-method-capi_efb307872f0d6af7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7388)

  **Call shape [`mpd_qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7388):**

  ```lm2
  number.decimal\mpdecimal\qsetstatus(input_ctx input_flags)
  ```

  **C implementation:** [context.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-247)

  Source: [mpdecimal.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-290) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7380) · [context.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_00050a387be62d53).

  <a id="reading-method-capi_00050a387be62d53"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7395)

  **Call shape [`mpd_qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7395):**

  ```lm2
  number.decimal\mpdecimal\qsettraps(input_ctx input_flags)
  ```

  **C implementation:** [context.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-237)

  Source: [mpdecimal.h.in:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-289) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7380) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_33ac85a9f1945ec6).

  <a id="reading-method-capi_33ac85a9f1945ec6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7601)

  quietly set a static decimal from an int32_t

  **Call shape [`mpd_qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7601):**

  ```lm2
  number.decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1131)

  Source: [mpdecimal.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1129) · [mpdecimal.h.in:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-415) · [LMX adapter: number.lm2:7574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7574)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e163903178c6d215).

  <a id="reading-method-capi_e163903178c6d215"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7658)

  quietly set a static decimal from an int64_t

  **Call shape [`mpd_qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7658):**

  ```lm2
  number.decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1148)

  Source: [mpdecimal.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1146) · [mpdecimal.h.in:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-667) · [LMX adapter: number.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_13254895d9bdcdab).

  <a id="reading-method-capi_13254895d9bdcdab"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7746)

  quietly assign a C integer type to an mpd_t with a static coefficient

  **Call shape [`mpd_qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7746):**

  ```lm2
  number.decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  quietly set a static decimal from an mpd_ssize_t

  </details>

  **C implementation:** [mpdecimal.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1097)

  Source: [mpdecimal.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1095) · [mpdecimal.h.in:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-413) · [LMX adapter: number.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0cebec6b55f2d282).

  <a id="reading-method-capi_0cebec6b55f2d282"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10205)

  quietly set a static decimal from a uint32_t

  **Call shape [`mpd_qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10205):**

  ```lm2
  number.decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1139)

  Source: [mpdecimal.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1137) · [mpdecimal.h.in:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-417) · [LMX adapter: number.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_811b08b4f675a6e2).

  <a id="reading-method-capi_811b08b4f675a6e2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10279)

  quietly set a static decimal from a uint64_t

  **Call shape [`mpd_qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10279):**

  ```lm2
  number.decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1156)

  Source: [mpdecimal.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1154) · [mpdecimal.h.in:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-668) · [LMX adapter: number.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e942bb9198ed978d).

  <a id="reading-method-capi_e942bb9198ed978d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7872)

  quietly set a static decimal from an mpd_uint_t

  **Call shape [`mpd_qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7872):**

  ```lm2
  number.decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1122)

  Source: [mpdecimal.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1120) · [mpdecimal.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-416) · [LMX adapter: number.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f37720e9e6a0f6bf).

  <a id="reading-method-capi_f37720e9e6a0f6bf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9805)

  **Call shape [`mpd_round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9805):**

  ```lm2
  number.decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

  Source: [mpdecimal.h.in:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-644) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_86352a1681e974ab).

  <a id="reading-method-capi_86352a1681e974ab"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9815)

  **Call shape [`mpd_round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9815):**

  ```lm2
  number.decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

  Source: [mpdecimal.h.in:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-643) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b9c598e307f2610e).

  <a id="reading-method-capi_b9c598e307f2610e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11053)

  Set data to const

  **Call shape [`mpd_set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11053):**

  ```lm2
  number.decimal\mpdecimal\set_const_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-717)

  Source: [mpdecimal.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-715) · [mpdecimal.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-748) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7cdd6d59b4a78de9).

  <a id="reading-method-capi_7cdd6d59b4a78de9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11060)

  Set to dynamic

  **Call shape [`mpd_set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11060):**

  ```lm2
  number.decimal\mpdecimal\set_dynamic(input_result)
  ```

  **C implementation:** [mpdecimal.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-680)

  Source: [mpdecimal.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-678) · [mpdecimal.h.in:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-743) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_696c1de3b48d09ac).

  <a id="reading-method-capi_696c1de3b48d09ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11067)

  Set data to dynamic

  **Call shape [`mpd_set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11067):**

  ```lm2
  number.decimal\mpdecimal\set_dynamic_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-694)

  Source: [mpdecimal.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-692) · [mpdecimal.h.in:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-745) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7fa2e124afca33ec).

  <a id="reading-method-capi_7fa2e124afca33ec"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L10333)

  Set flags, preserving memory attributes.

  **Call shape [`mpd_set_flags`](../../docs/core_catalog/bindings/number.lm2#L10333):**

  ```lm2
  number.decimal\mpdecimal\set_flags(input_result input_flags)
  ```

  **C implementation:** [mpdecimal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-732)

  Source: [mpdecimal.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-730) · [mpdecimal.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-750) · [LMX adapter: number.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4a879a9d551a11b3).

  <a id="reading-method-capi_4a879a9d551a11b3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7616)

  **Call shape [`mpd_set_i32`](../../docs/core_catalog/bindings/number.lm2#L7616):**

  ```lm2
  number.decimal\mpdecimal\set_i32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

  Source: [mpdecimal.h.in:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-565) · [LMX adapter: number.lm2:7606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7606) · [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_06e17d7748be1163).

  <a id="reading-method-capi_06e17d7748be1163"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7673)

  **Call shape [`mpd_set_i64`](../../docs/core_catalog/bindings/number.lm2#L7673):**

  ```lm2
  number.decimal\mpdecimal\set_i64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

  Source: [mpdecimal.h.in:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-569) · [LMX adapter: number.lm2:7663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7663) · [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb87744862b1323b).

  <a id="reading-method-capi_eb87744862b1323b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11074)

  Set infinity

  **Call shape [`mpd_set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11074):**

  ```lm2
  number.decimal\mpdecimal\set_infinity(input_result)
  ```

  **C implementation:** [mpdecimal.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-642)

  Source: [mpdecimal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-640) · [mpdecimal.h.in:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-738) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c9572159f27bf97).

  <a id="reading-method-capi_9c9572159f27bf97"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L11081)

  Set to negative

  **Call shape [`mpd_set_negative`](../../docs/core_catalog/bindings/number.lm2#L11081):**

  ```lm2
  number.decimal\mpdecimal\set_negative(input_result)
  ```

  **C implementation:** [mpdecimal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-666)

  Source: [mpdecimal.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-664) · [mpdecimal.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-741) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fb680819e2214c44).

  <a id="reading-method-capi_fb680819e2214c44"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L11088)

  Set to positive

  **Call shape [`mpd_set_positive`](../../docs/core_catalog/bindings/number.lm2#L11088):**

  ```lm2
  number.decimal\mpdecimal\set_positive(input_result)
  ```

  **C implementation:** [mpdecimal.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-673)

  Source: [mpdecimal.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-671) · [mpdecimal.h.in:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-742) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_62db07bba1f38cc0).

  <a id="reading-method-capi_62db07bba1f38cc0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11095)

  Set qNaN

  **Call shape [`mpd_set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11095):**

  ```lm2
  number.decimal\mpdecimal\set_qnan(input_result)
  ```

  **C implementation:** [mpdecimal.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-650)

  Source: [mpdecimal.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-648) · [mpdecimal.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-739) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c2f97f04a02f75a1).

  <a id="reading-method-capi_c2f97f04a02f75a1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11102)

  Set data to shared

  **Call shape [`mpd_set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11102):**

  ```lm2
  number.decimal\mpdecimal\set_shared_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-709)

  Source: [mpdecimal.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-707) · [mpdecimal.h.in:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-747) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_845fb43957813535).

  <a id="reading-method-capi_845fb43957813535"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L10345)

  Set sign

  **Call shape [`mpd_set_sign`](../../docs/core_catalog/bindings/number.lm2#L10345):**

  ```lm2
  number.decimal\mpdecimal\set_sign(input_result input_sign)
  ```

  **C implementation:** [mpdecimal.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-624)

  Source: [mpdecimal.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-622) · [mpdecimal.h.in:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-735) · [LMX adapter: number.lm2:10337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bcabcce5036cb73e).

  <a id="reading-method-capi_bcabcce5036cb73e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L11109)

  Set sNaN

  **Call shape [`mpd_set_snan`](../../docs/core_catalog/bindings/number.lm2#L11109):**

  ```lm2
  number.decimal\mpdecimal\set_snan(input_result)
  ```

  **C implementation:** [mpdecimal.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-658)

  Source: [mpdecimal.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-656) · [mpdecimal.h.in:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-740) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f0371a9040fc06d).

  <a id="reading-method-capi_6f0371a9040fc06d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7762)

  set mpd from signed integer

  **Call shape [`mpd_set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7762):**

  ```lm2
  number.decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-189)

  Source: [mpsignal.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-187) · [mpdecimal.h.in:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-564) · [LMX adapter: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a209d3fa84fe84a6).

  <a id="reading-method-capi_a209d3fa84fe84a6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L11116)

  Set to static

  **Call shape [`mpd_set_static`](../../docs/core_catalog/bindings/number.lm2#L11116):**

  ```lm2
  number.decimal\mpdecimal\set_static(input_result)
  ```

  **C implementation:** [mpdecimal.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-687)

  Source: [mpdecimal.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-685) · [mpdecimal.h.in:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-744) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fe43a77da9c31e6d).

  <a id="reading-method-capi_fe43a77da9c31e6d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11123)

  Set data to static

  **Call shape [`mpd_set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11123):**

  ```lm2
  number.decimal\mpdecimal\set_static_data(input_result)
  ```

  **C implementation:** [mpdecimal.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-701)

  Source: [mpdecimal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-699) · [mpdecimal.h.in:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-746) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99cd67865d0c4ad2).

  <a id="reading-method-capi_99cd67865d0c4ad2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7458)

  **Call shape [`mpd_set_string`](../../docs/core_catalog/bindings/number.lm2#L7458):**

  ```lm2
  number.decimal\mpdecimal\set_string(input_result input_s input_ctx)
  ```

  **C implementation:** [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

  Source: [mpdecimal.h.in:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-558) · [LMX adapter: number.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7447) · [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_eb39b3f1d3245c8c).

  <a id="reading-method-capi_eb39b3f1d3245c8c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L10220)

  **Call shape [`mpd_set_u32`](../../docs/core_catalog/bindings/number.lm2#L10220):**

  ```lm2
  number.decimal\mpdecimal\set_u32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

  Source: [mpdecimal.h.in:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-567) · [LMX adapter: number.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10210) · [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fa9d843549a2d233).

  <a id="reading-method-capi_fa9d843549a2d233"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L10294)

  **Call shape [`mpd_set_u64`](../../docs/core_catalog/bindings/number.lm2#L10294):**

  ```lm2
  number.decimal\mpdecimal\set_u64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

  Source: [mpdecimal.h.in:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-570) · [LMX adapter: number.lm2:10284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10284) · [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ed1508852758315e).

  <a id="reading-method-capi_ed1508852758315e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L7888)

  set mpd from unsigned integer

  **Call shape [`mpd_set_uint`](../../docs/core_catalog/bindings/number.lm2#L7888):**

  ```lm2
  number.decimal\mpdecimal\set_uint(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-216)

  Source: [mpsignal.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-214) · [mpdecimal.h.in:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-566) · [LMX adapter: number.lm2:7877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7877)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c061783771108727).

  <a id="reading-method-capi_c061783771108727"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L11130)

  set number of decimal digits in the coefficient

  **Call shape [`mpd_setdigits`](../../docs/core_catalog/bindings/number.lm2#L11130):**

  ```lm2
  number.decimal\mpdecimal\setdigits(input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set digits. Assumption: result->len is initialized and > 0.

  </details>

  **C implementation:** [mpdecimal.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-616)

  Source: [mpdecimal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-614) · [mpdecimal.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-733) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_20c51e6173227caf).

  <a id="reading-method-capi_20c51e6173227caf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L10247)

  set to NaN with error flags

  **Call shape [`mpd_seterror`](../../docs/core_catalog/bindings/number.lm2#L10247):**

  ```lm2
  number.decimal\mpdecimal\seterror(input_result input_flags input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set result of NaN with an error status

  </details>

  **C implementation:** [mpdecimal.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1086)

  Source: [mpdecimal.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1084) · [mpdecimal.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-393) · [LMX adapter: number.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d984798d3580c9d6).

  <a id="reading-method-capi_d984798d3580c9d6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10547)

  Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

  **Call shape [`mpd_setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10547):**

  ```lm2
  number.decimal\mpdecimal\setminalloc(input_n)
  ```

  **C implementation:** [context.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-50)

  Source: [context.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-45) · [mpdecimal.h.in:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-268) · [LMX adapter: number.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_449b5b3db138e472).

  <a id="reading-method-capi_449b5b3db138e472"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L10359)

  set a special with sign and type

  **Call shape [`mpd_setspecial`](../../docs/core_catalog/bindings/number.lm2#L10359):**

  ```lm2
  number.decimal\mpdecimal\setspecial(input_result input_sign input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a special number from a triple

  </details>

  **C implementation:** [mpdecimal.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1076)

  Source: [mpdecimal.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1074) · [mpdecimal.h.in:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-395) · [LMX adapter: number.lm2:10350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10350)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_73e9658e26b13252).

  <a id="reading-method-capi_73e9658e26b13252"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6903)

  print conditions to buffer, separated by spaces

  **Call shape [`mpd_snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6903):**

  ```lm2
  number.decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
  ```

  **C implementation:** [io.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1478)

  Source: [io.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1476) · [mpdecimal.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-381) · [LMX adapter: number.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2f8fb6fa09f49f91).

  <a id="reading-method-capi_2f8fb6fa09f49f91"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7626)

  **Call shape [`mpd_sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7626):**

  ```lm2
  number.decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

  Source: [mpdecimal.h.in:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-561) · [LMX adapter: number.lm2:7606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7606) · [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_99e68c4ab8f4d054).

  <a id="reading-method-capi_99e68c4ab8f4d054"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7683)

  **Call shape [`mpd_sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7683):**

  ```lm2
  number.decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

  Source: [mpdecimal.h.in:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-669) · [LMX adapter: number.lm2:7663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7663) · [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_43d6f20a463f848f).

  <a id="reading-method-capi_43d6f20a463f848f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7773)

  set static mpd from signed integer

  **Call shape [`mpd_sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7773):**

  ```lm2
  number.decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-135)

  Source: [mpsignal.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-133) · [mpdecimal.h.in:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-560) · [LMX adapter: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3d124cfe6ed39ab2).

  <a id="reading-method-capi_3d124cfe6ed39ab2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10230)

  **Call shape [`mpd_sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10230):**

  ```lm2
  number.decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

  Source: [mpdecimal.h.in:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-563) · [LMX adapter: number.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10210) · [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db361987e08c9cc8).

  <a id="reading-method-capi_db361987e08c9cc8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10304)

  **Call shape [`mpd_sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10304):**

  ```lm2
  number.decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

  Source: [mpdecimal.h.in:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-670) · [LMX adapter: number.lm2:10284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10284) · [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_03cd21ef3f5b8a7f).

  <a id="reading-method-capi_03cd21ef3f5b8a7f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7899)

  set static mpd from unsigned integer

  **Call shape [`mpd_sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7899):**

  ```lm2
  number.decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-162)

  Source: [mpsignal.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-160) · [mpdecimal.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-562) · [LMX adapter: number.lm2:7877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7877)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c380eb506f2570ac).

  <a id="reading-method-capi_c380eb506f2570ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L6985)

  **Call shape [`mpd_to_eng`](../../docs/core_catalog/bindings/number.lm2#L6985):**

  ```lm2
  number.decimal\mpdecimal\to_eng(input_dec input_fmt)
  ```

  **C implementation:** [io.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-660)

  Source: [mpdecimal.h.in:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-369) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6977) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_be3b64fd80f351ac).

  <a id="reading-method-capi_be3b64fd80f351ac"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10386)

  **Call shape [`mpd_to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10386):**

  ```lm2
  number.decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
  ```

  **C implementation:** [io.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-680)

  Source: [mpdecimal.h.in:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-371) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10376) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_27bc65fbb08e2ac4).

  <a id="reading-method-capi_27bc65fbb08e2ac4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L6993)

  output to a string

  **Call shape [`mpd_to_sci`](../../docs/core_catalog/bindings/number.lm2#L6993):**

  ```lm2
  number.decimal\mpdecimal\to_sci(input_dec input_fmt)
  ```

  **C implementation:** [io.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-649)

  Source: [mpdecimal.h.in:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-367) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6977) · [mpdecimal.h.in:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-368) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c66a0b2cee26d33b).

  <a id="reading-method-capi_c66a0b2cee26d33b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10394)

  **Call shape [`mpd_to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10394):**

  ```lm2
  number.decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
  ```

  **C implementation:** [io.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-671)

  Source: [mpdecimal.h.in:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-370) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10376) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb338f5ca9b58195).

  <a id="reading-method-capi_bb338f5ca9b58195"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number.decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6109)

  **Call shape [`decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6109):**

  ```lm2
  number.decimal\decnumber\decQuadClassString(input_arg1)
  ```

  **C implementation:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

  Source: [decQuad.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-151) · [LMX adapter: number.lm2:6104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6104) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_922396eebd770d02).

  <a id="reading-method-capi_922396eebd770d02"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5303)

  Utilities and conversions, extractors, etc.)

  **Call shape [`decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5303):**

  ```lm2
  number.decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decQuad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-82) · [LMX adapter: number.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5288) · [decQuad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-83) · [LMX adapter: number.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_72816b36f55f256d).

  <a id="reading-method-capi_72816b36f55f256d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5255)

  **Call shape [`decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5255):**

  ```lm2
  number.decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  Source: [decQuad.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-84) · [LMX adapter: number.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5248) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d384c570acc8ebe3).

  <a id="reading-method-capi_d384c570acc8ebe3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5273)

  **Call shape [`decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5273):**

  ```lm2
  number.decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decQuad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-85) · [LMX adapter: number.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5260) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dc732c1322a4da4c).

  <a id="reading-method-capi_dc732c1322a4da4c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5283)

  **Call shape [`decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5283):**

  ```lm2
  number.decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decQuad.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-86) · [LMX adapter: number.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5260) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_49daef7eacc123c6).

  <a id="reading-method-capi_49daef7eacc123c6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5228)

  **Call shape [`decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5228):**

  ```lm2
  number.decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decQuad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-87) · [LMX adapter: number.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5218) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_05207857cfaa479e).

  <a id="reading-method-capi_05207857cfaa479e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5673)

  **Call shape [`decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5673):**

  ```lm2
  number.decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  Source: [decQuad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-88) · [LMX adapter: number.lm2:5666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5666) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a1c7d2bb66cd75c5).

  <a id="reading-method-capi_a1c7d2bb66cd75c5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3986)

  **Call shape [`decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3986):**

  ```lm2
  number.decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decQuad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-89) · [LMX adapter: number.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3978) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6832a3cedc6ae7c0).

  <a id="reading-method-capi_6832a3cedc6ae7c0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6128)

  **Call shape [`decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6128):**

  ```lm2
  number.decimal\decnumber\decQuadGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decQuad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-90) · [LMX adapter: number.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6123) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3d485108e85aacfe).

  <a id="reading-method-capi_3d485108e85aacfe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5243)

  **Call shape [`decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5243):**

  ```lm2
  number.decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decQuad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-91) · [LMX adapter: number.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5233) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e873aac6e620efdd).

  <a id="reading-method-capi_e873aac6e620efdd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5661)

  **Call shape [`decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5661):**

  ```lm2
  number.decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decQuad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-92) · [LMX adapter: number.lm2:5652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5652) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4d4ee9961f2b3304).

  <a id="reading-method-capi_4d4ee9961f2b3304"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3880)

  **Call shape [`decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3880):**

  ```lm2
  number.decimal\decnumber\decQuadShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decQuad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-93) · [LMX adapter: number.lm2:3874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3874) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_33473a4a5ecaf158).

  <a id="reading-method-capi_33473a4a5ecaf158"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3963)

  **Call shape [`decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3963):**

  ```lm2
  number.decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decQuad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-94) · [LMX adapter: number.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3952) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d4aabec026564d22).

  <a id="reading-method-capi_d4aabec026564d22"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3892)

  **Call shape [`decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3892):**

  ```lm2
  number.decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decQuad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-95) · [LMX adapter: number.lm2:3885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3885) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_37dde2db560afc79).

  <a id="reading-method-capi_37dde2db560afc79"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3914)

  **Call shape [`decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3914):**

  ```lm2
  number.decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  Source: [decQuad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-96) · [LMX adapter: number.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3903) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7b5dc7f8c8dc8a87).

  <a id="reading-method-capi_7b5dc7f8c8dc8a87"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3923)

  **Call shape [`decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3923):**

  ```lm2
  number.decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  Source: [decQuad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-97) · [LMX adapter: number.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3903) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ac8274b712698ae7).

  <a id="reading-method-capi_ac8274b712698ae7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5629)

  **Call shape [`decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5629):**

  ```lm2
  number.decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  Source: [decQuad.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-133) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bba5e66210bf5b1c).

  <a id="reading-method-capi_bba5e66210bf5b1c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5647)

  **Call shape [`decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5647):**

  ```lm2
  number.decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  Source: [decQuad.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-132) · [LMX adapter: number.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5634) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7a3af058ae375a9d).

  <a id="reading-method-capi_7a3af058ae375a9d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3973)

  **Call shape [`decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3973):**

  ```lm2
  number.decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decQuad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-98) · [LMX adapter: number.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3952) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_575d78feb4daf59f).

  <a id="reading-method-capi_575d78feb4daf59f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3898)

  **Call shape [`decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3898):**

  ```lm2
  number.decimal\decnumber\decQuadToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decQuad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-99) · [LMX adapter: number.lm2:3885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3885) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_418ecba25574ac32).

  <a id="reading-method-capi_418ecba25574ac32"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3938)

  **Call shape [`decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3938):**

  ```lm2
  number.decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  Source: [decQuad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-100) · [LMX adapter: number.lm2:3927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3927) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_82b8da62336bfa72).

  <a id="reading-method-capi_82b8da62336bfa72"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3947)

  **Call shape [`decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3947):**

  ```lm2
  number.decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  Source: [decQuad.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-101) · [LMX adapter: number.lm2:3927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3927) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b7a12e2de3a5afd1).

  <a id="reading-method-capi_b7a12e2de3a5afd1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5812)

  decNumber conversions

  **Call shape [`decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5812):**

  ```lm2
  number.decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal128.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-74)

  Source: [decimal128.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-72) · [LMX adapter: number.lm2:5801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5801) · [decimal128.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-73) · [LMX adapter: number.lm2:5801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5801)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_95431fe9de508da7).

  <a id="reading-method-capi_95431fe9de508da7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5796)

  String conversions

  **Call shape [`decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5796):**

  ```lm2
  number.decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal128.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-451)

  Source: [decimal128.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-67) · [LMX adapter: number.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5784) · [decimal128.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-68) · [LMX adapter: number.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c38a5d3b10539a7b).

  <a id="reading-method-capi_c38a5d3b10539a7b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4078)

  **Call shape [`decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4078):**

  ```lm2
  number.decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

  Source: [decimal128.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-70) · [LMX adapter: number.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4071) · [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b9586f949d78839a).

  <a id="reading-method-capi_b9586f949d78839a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4096)

  **Call shape [`decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4096):**

  ```lm2
  number.decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_91a0d1217b142049"></a>
  **LMX example · `decimal128ToNumber`**

  Save the address returned by `decimal128ToNumber` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal128.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-189)

  Source: [decimal128.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-75) · [LMX adapter: number.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4089) · [decimal128.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_91a0d1217b142049).

  <a id="reading-method-capi_91a0d1217b142049"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4084)

  **Call shape [`decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4084):**

  ```lm2
  number.decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

  Source: [decimal128.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-69) · [LMX adapter: number.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4071) · [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e2f2e264928b8e15).

  <a id="reading-method-capi_e2f2e264928b8e15"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal32"></a>
### decimal32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number.decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5751)

  Utilities (binary argument(s) or result, extractors, etc.)

  **Call shape [`decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5751):**

  ```lm2
  number.decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

  Source: [decSingle.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-56) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decSingle.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-57) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cf976dca26a472ef).

  <a id="reading-method-capi_cf976dca26a472ef"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5721)

  **Call shape [`decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5721):**

  ```lm2
  number.decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

  Source: [decSingle.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-58) · [LMX adapter: number.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5708) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bcdf1cfccd7c656).

  <a id="reading-method-capi_2bcdf1cfccd7c656"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5731)

  **Call shape [`decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5731):**

  ```lm2
  number.decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

  Source: [decSingle.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-59) · [LMX adapter: number.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5708) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_602b65b8b50cf3a9).

  <a id="reading-method-capi_602b65b8b50cf3a9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5688)

  **Call shape [`decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5688):**

  ```lm2
  number.decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

  Source: [decSingle.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-60) · [LMX adapter: number.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5678) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ad0fd95341f5dd91).

  <a id="reading-method-capi_ad0fd95341f5dd91"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5765)

  **Call shape [`decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5765):**

  ```lm2
  number.decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

  Source: [decSingle.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-61) · [LMX adapter: number.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5756) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_03a60060eb3b26b2).

  <a id="reading-method-capi_03a60060eb3b26b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4066)

  **Call shape [`decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4066):**

  ```lm2
  number.decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

  Source: [decSingle.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-62) · [LMX adapter: number.lm2:4058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4058) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f93ff981eb41c900).

  <a id="reading-method-capi_f93ff981eb41c900"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6223)

  **Call shape [`decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6223):**

  ```lm2
  number.decimal\decnumber\decSingleGetExponent(input_arg1)
  ```

  **C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

  Source: [decSingle.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-63) · [LMX adapter: number.lm2:6218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6218) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8520f675cf5f8b55).

  <a id="reading-method-capi_8520f675cf5f8b55"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5703)

  **Call shape [`decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5703):**

  ```lm2
  number.decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

  Source: [decSingle.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-64) · [LMX adapter: number.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5693) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_bc20bf1a11dcc32e).

  <a id="reading-method-capi_bc20bf1a11dcc32e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5779)

  **Call shape [`decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5779):**

  ```lm2
  number.decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

  Source: [decSingle.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-65) · [LMX adapter: number.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5770) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_19b6ab2c1f7a875d).

  <a id="reading-method-capi_19b6ab2c1f7a875d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3997)

  **Call shape [`decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3997):**

  ```lm2
  number.decimal\decnumber\decSingleShow(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

  Source: [decSingle.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-66) · [LMX adapter: number.lm2:3991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3991) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0eb08595f8565dbe).

  <a id="reading-method-capi_0eb08595f8565dbe"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4043)

  **Call shape [`decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4043):**

  ```lm2
  number.decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

  Source: [decSingle.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-67) · [LMX adapter: number.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4032) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0113dadab6370ce3).

  <a id="reading-method-capi_0113dadab6370ce3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4009)

  **Call shape [`decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4009):**

  ```lm2
  number.decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

  Source: [decSingle.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-68) · [LMX adapter: number.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4002) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9559c02dfa211e84).

  <a id="reading-method-capi_9559c02dfa211e84"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4053)

  **Call shape [`decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4053):**

  ```lm2
  number.decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

  Source: [decSingle.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-69) · [LMX adapter: number.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4032) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_079be26c5df97cb1).

  <a id="reading-method-capi_079be26c5df97cb1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4015)

  **Call shape [`decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4015):**

  ```lm2
  number.decimal\decnumber\decSingleToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

  Source: [decSingle.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-70) · [LMX adapter: number.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4002) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2263f3ddd7255a59).

  <a id="reading-method-capi_2263f3ddd7255a59"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4027)

  **Call shape [`decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4027):**

  ```lm2
  number.decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
  ```

  **C implementation:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

  Source: [decSingle.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-71) · [LMX adapter: number.lm2:4020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4020) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a112334e94791ebc).

  <a id="reading-method-capi_a112334e94791ebc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5857)

  decNumber conversions

  **Call shape [`decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5857):**

  ```lm2
  number.decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-74)

  Source: [decimal32.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-72) · [LMX adapter: number.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5846) · [decimal32.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-73) · [LMX adapter: number.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0efa4c72367f9cdb).

  <a id="reading-method-capi_0efa4c72367f9cdb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5841)

  String conversions

  **Call shape [`decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5841):**

  ```lm2
  number.decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decimal32.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-378)

  Source: [decimal32.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-67) · [LMX adapter: number.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5829) · [decimal32.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-68) · [LMX adapter: number.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5829)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d5a7e94343a976f3).

  <a id="reading-method-capi_d5a7e94343a976f3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4108)

  **Call shape [`decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4108):**

  ```lm2
  number.decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

  Source: [decimal32.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-70) · [LMX adapter: number.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4101) · [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1a14a53fe85953cb).

  <a id="reading-method-capi_1a14a53fe85953cb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4126)

  **Call shape [`decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4126):**

  ```lm2
  number.decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_8efa091a8ee2e453"></a>
  **LMX example · `decimal32ToNumber`**

  Save the address returned by `decimal32ToNumber` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal32.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-179)

  Source: [decimal32.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-75) · [LMX adapter: number.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4119) · [decimal32.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8efa091a8ee2e453).

  <a id="reading-method-capi_8efa091a8ee2e453"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4114)

  **Call shape [`decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4114):**

  ```lm2
  number.decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

  Source: [decimal32.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-69) · [LMX adapter: number.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4101) · [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c2831c7d932e9b11).

  <a id="reading-method-capi_c2831c7d932e9b11"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
