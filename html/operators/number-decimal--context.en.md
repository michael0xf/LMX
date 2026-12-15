# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Prepare the context before calculating: choose precision, exponent limits, rounding and error handling. After an operation, read accumulated status flags, save them or clear them before the next calculation sequence.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3613) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6861) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | For `decContext*`, the context being modified/read. In `TestSavedStatus`, previously saved flags. |
| `arg2`, `arg3` | Mask/saved flags; `RestoreStatus` takes the value in `arg2` and mask in `arg3`. For `Default`, `arg2` selects a standard settings set. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6277)

  **Call shape [`decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6277):**

  ```lm2
  number\decimal\decnumber\decContextZeroStatus(input_arg1)
  ```

  **C implementation:** [decContext.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-433)

  Source: [decContext.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-252) · [LMX adapter: number.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6272) · [decContext.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8f521121c6d065f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4214)

  decContext routines

  **Call shape [`decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4214):**

  ```lm2
  number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-54)

  Source: [decContext.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-236) · [LMX adapter: number.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4205) · [decContext.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-237) · [LMX adapter: number.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e168a2c7676bcdcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4200)

  **Call shape [`decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4200):**

  ```lm2
  number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72)

  Source: [decContext.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-238) · [LMX adapter: number.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4192) · [decContext.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b25d302a4f4d2d32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4263)

  **Call shape [`decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4263):**

  ```lm2
  number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decContext.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165)

  Source: [decContext.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-241) · [LMX adapter: number.lm2:4254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4254) · [decContext.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_59fc33ed9502cdf6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4242)

  **Call shape [`decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4242):**

  ```lm2
  number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182)

  Source: [decContext.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-242) · [LMX adapter: number.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4234) · [decContext.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_064ff5fc33edb5ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6352)

  **Call shape [`decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6352):**

  ```lm2
  number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [decContext.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407)

  Source: [decContext.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-250) · [LMX adapter: number.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6346) · [decContext.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_29b390a260c00729).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4249)

  **Call shape [`decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4249):**

  ```lm2
  number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
  ```

  <a id="worked-capi_fe75137035c1e9cb"></a>
  **LMX example · `decContextTestStatus`**

  Compare the result of `decContextTestStatus` with a reference value `expected` of the same type.

  ```lm2
  observed :uint32_t number\decimal\decnumber\decContextTestStatus(inputDecContext1 inputUint32T2)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [decContext.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421)

  Source: [decContext.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-251) · [LMX adapter: number.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4234) · [decContext.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fe75137035c1e9cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="example-capi_29b390a260c00729"></a>
#### LMX example · `decContextTestSavedStatus`

Bits 0 and 2 are set in a saved decimal status word, giving the value 5. Mask 1 selects just the low bit.

```lm2
SavedFlag:
    return: uint32_t
    run:
        uint32_t: status := 5, mask := 1
        return: number\decimal\decnumber\decContextTestSavedStatus(status mask)
```

The result is 1 because that flag is set. Mask 4 would check the other set bit.

[`decContextTestSavedStatus`](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_29b390a260c00729) · [Reference inputs](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L64)

**Practical examples**

- [An exact sum of decimal prices](../../docs/core_catalog/bindings/help/base_decnumber.md#scenario-more_science_decimal_invoice)

<a id="family-decimal64"></a>
### decimal64 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4372)

  **Call shape [`decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4372):**

  ```lm2
  number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

  Source: [decDouble.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-122) · [LMX adapter: number.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4358) · [decBasic.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_62b186fcc3abcae4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4378)

  **Call shape [`decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4378):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

  Source: [decDouble.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-123) · [LMX adapter: number.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4358) · [decBasic.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_29bc7fb87f8142ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4384)

  **Call shape [`decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4384):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

  Source: [decDouble.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-124) · [LMX adapter: number.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4358) · [decBasic.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7bf8ed02a46de527).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6014)

  **Call shape [`decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6014):**

  ```lm2
  number\decimal\decnumber\decDoubleDigits(input_arg1)
  ```

  **C implementation:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  Source: [decDouble.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-130) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6009) · [decBasic.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7d69e9d849e87b9c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6090)

  **Call shape [`decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6090):**

  ```lm2
  number\decimal\decnumber\decDoubleRadix(input_arg1)
  ```

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decDouble.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-145) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6009) · [decCommon.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_20fbfc867f74baea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L5941)

  **Call shape [`decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L5941):**

  ```lm2
  number\decimal\decnumber\decDoubleVersion()
  ```

  <a id="worked-capi_4f60a11ef1901a7d"></a>
  **LMX example · `decDoubleVersion`**

  Save the address returned by `decDoubleVersion` and check it before accessing the data.

  ```lm2
  const: address :@char number\decimal\decnumber\decDoubleVersion()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decDouble.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-147) · [LMX adapter: number.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4f60a11ef1901a7d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string. |
| `result`, `a`, `dec` | Destination number, input number or mutable mpdecimal object. |
| `nmemb`, `size`, `nwords`, `ptr` | Element count, size in bytes/machine words and existing block for memory management. |
| `prec`, `ctx` | Precision in decimal digits and context holding rounding, exponent limits and status flags. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4792)

  **Call shape [`decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4792):**

  ```lm2
  number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3350)

  Source: [decNumber.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-153) · [LMX adapter: number.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4785) · [decNumber.c:3342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_567ad1de010d57de).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4798)

  **Call shape [`decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4798):**

  ```lm2
  number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3390)

  Source: [decNumber.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-154) · [LMX adapter: number.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4785) · [decNumber.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a86896751c0e88c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4804)

  **Call shape [`decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4804):**

  ```lm2
  number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
  ```

  **C implementation:** [decNumber.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3411)

  Source: [decNumber.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-155) · [LMX adapter: number.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4785) · [decNumber.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3404)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3b45f7cde7459643).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L5946)

  **Call shape [`decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L5946):**

  ```lm2
  number\decimal\decnumber\decNumberVersion()
  ```

  **C implementation:** [decNumber.c:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3573)

  Source: [decNumber.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-161) · [LMX adapter: number.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3ce24317240c3f25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\alloc`](../../docs/core_catalog/bindings/number.lm2#L10497)

  malloc with overflow checking

  **Call shape [`mpd_alloc`](../../docs/core_catalog/bindings/number.lm2#L10497):**

  ```lm2
  number\decimal\mpdecimal\alloc(input_nmemb input_size)
  ```

  **C implementation:** [mpalloc.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-81)

  Source: [mpalloc.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-79) · [mpdecimal.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-780) · [LMX adapter: number.lm2:10490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10490)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b44749eaae8e04f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\basiccontext`](../../docs/core_catalog/bindings/number.lm2#L10994)

  **Call shape [`mpd_basiccontext`](../../docs/core_catalog/bindings/number.lm2#L10994):**

  ```lm2
  number\decimal\mpdecimal\basiccontext(input_ctx)
  ```

  **C implementation:** [context.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-114)

  Source: [mpdecimal.h.in:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-273) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10989) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1fa56f95eb64471d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\calloc`](../../docs/core_catalog/bindings/number.lm2#L10504)

  calloc with overflow checking

  **Call shape [`mpd_calloc`](../../docs/core_catalog/bindings/number.lm2#L10504):**

  ```lm2
  number\decimal\mpdecimal\calloc(input_nmemb input_size)
  ```

  **C implementation:** [mpalloc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-95)

  Source: [mpalloc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-93) · [mpdecimal.h.in:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-781) · [LMX adapter: number.lm2:10490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10490)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c6b7d5595383d43f).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11150)

  emulate calloc if it is not available

  **Call shape [`mpd_callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11150):**

  ```lm2
  number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
  ```

  **C implementation:** [mpalloc.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-56)

  Source: [mpalloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-54) · [mpdecimal.h.in:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-778) · [LMX adapter: number.lm2:11143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bedc06eac1fdc8ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\clear_flags`](../../docs/core_catalog/bindings/number.lm2#L11038)

  Clear flags, preserving memory attributes.

  **Call shape [`mpd_clear_flags`](../../docs/core_catalog/bindings/number.lm2#L11038):**

  ```lm2
  number\decimal\mpdecimal\clear_flags(input_result)
  ```

  **C implementation:** [mpdecimal.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-725)

  Source: [mpdecimal.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-723) · [mpdecimal.h.in:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-749) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3ab4989bee4c367e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy`](../../docs/core_catalog/bindings/number.lm2#L9669)

  **Call shape [`mpd_copy`](../../docs/core_catalog/bindings/number.lm2#L9669):**

  ```lm2
  number\decimal\mpdecimal\copy(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332)

  Source: [mpdecimal.h.in:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-582) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9631) · [mpsignal.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b98bc7f7cfa2925c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9678)

  **Call shape [`mpd_copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9678):**

  ```lm2
  number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347)

  Source: [mpdecimal.h.in:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-584) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9631) · [mpsignal.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c9321b91f625da4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_flags`](../../docs/core_catalog/bindings/number.lm2#L7956)

  Copy flags, preserving memory attributes of result.

  **Call shape [`mpd_copy_flags`](../../docs/core_catalog/bindings/number.lm2#L7956):**

  ```lm2
  number\decimal\mpdecimal\copy_flags(input_result input_a)
  ```

  **C implementation:** [mpdecimal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-740)

  Source: [mpdecimal.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-738) · [mpdecimal.h.in:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-751) · [LMX adapter: number.lm2:7947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3e9e565af4d31c34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9687)

  **Call shape [`mpd_copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9687):**

  ```lm2
  number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356)

  Source: [mpdecimal.h.in:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-585) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9631) · [mpsignal.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_547d9548bddad85a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L11000)

  **Call shape [`mpd_defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L11000):**

  ```lm2
  number\decimal\mpdecimal\defaultcontext(input_ctx)
  ```

  **C implementation:** [context.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-100)

  Source: [mpdecimal.h.in:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-272) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10989) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_65243e90af971d6b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\del`](../../docs/core_catalog/bindings/number.lm2#L11028)

  Free a decimal

  **Call shape [`mpd_del`](../../docs/core_catalog/bindings/number.lm2#L11028):**

  ```lm2
  number\decimal\mpdecimal\del(input_dec)
  ```

  **C implementation:** [mpdecimal.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-463)

  Source: [mpdecimal.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-461) · [mpdecimal.h.in:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-788) · [LMX adapter: number.lm2:11022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_61aef8140fda7f80).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L10974)

  **Call shape [`mpd_dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L10974):**

  ```lm2
  number\decimal\mpdecimal\dflt_traphandler(input_arg1)
  ```

  **C implementation:** [context.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-36)

  Source: [mpdecimal.h.in:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-266) · [LMX adapter: number.lm2:10969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10969) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_89dbb5502f148d02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etiny`](../../docs/core_catalog/bindings/number.lm2#L10656)

  Etiny

  **Call shape [`mpd_etiny`](../../docs/core_catalog/bindings/number.lm2#L10656):**

  ```lm2
  number\decimal\mpdecimal\etiny(input_ctx)
  ```

  **C implementation:** [mpdecimal.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-208)

  Source: [mpdecimal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-206) · [mpdecimal.h.in:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-679) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4d622cdac52ff6a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etop`](../../docs/core_catalog/bindings/number.lm2#L10663)

  Etop: used for folding down in IEEE clamping

  **Call shape [`mpd_etop`](../../docs/core_catalog/bindings/number.lm2#L10663):**

  ```lm2
  number\decimal\mpdecimal\etop(input_ctx)
  ```

  **C implementation:** [mpdecimal.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-215)

  Source: [mpdecimal.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-213) · [mpdecimal.h.in:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-680) · [LMX adapter: number.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9af891476ec58b63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\init`](../../docs/core_catalog/bindings/number.lm2#L7376)

  **Call shape [`mpd_init`](../../docs/core_catalog/bindings/number.lm2#L7376):**

  ```lm2
  number\decimal\mpdecimal\init(input_ctx input_prec)
  ```

  **C implementation:** [context.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-67)

  Source: [mpdecimal.h.in:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-269) · [LMX adapter: number.lm2:7369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7369) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a6f52e7342ecca20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsd`](../../docs/core_catalog/bindings/number.lm2#L10570)

  least significant digit of a word

  **Call shape [`mpd_lsd`](../../docs/core_catalog/bindings/number.lm2#L10570):**

  ```lm2
  number\decimal\mpdecimal\lsd(input_word)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Least significant digit of a word

  </details>

  **C implementation:** [mpdecimal.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-240)

  Source: [mpdecimal.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-238) · [mpdecimal.h.in:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-685) · [LMX adapter: number.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_acb9bf6efca24a86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msd`](../../docs/core_catalog/bindings/number.lm2#L10577)

  most significant digit of a word

  **Call shape [`mpd_msd`](../../docs/core_catalog/bindings/number.lm2#L10577):**

  ```lm2
  number\decimal\mpdecimal\msd(input_word)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Most significant digit of a word

  </details>

  **C implementation:** [mpdecimal.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-230)

  Source: [mpdecimal.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-228) · [mpdecimal.h.in:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-683) · [LMX adapter: number.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_751febe7d1019078).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msword`](../../docs/core_catalog/bindings/number.lm2#L10944)

  Most significant word

  **Call shape [`mpd_msword`](../../docs/core_catalog/bindings/number.lm2#L10944):**

  ```lm2
  number\decimal\mpdecimal\msword(input_dec)
  ```

  **C implementation:** [mpdecimal.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-222)

  Source: [mpdecimal.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-220) · [mpdecimal.h.in:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-681) · [LMX adapter: number.lm2:10937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e04b279200f89c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\new`](../../docs/core_catalog/bindings/number.lm2#L10985)

  Allocate new decimal. Caller can check for NULL or MPD_Malloc_error. Raises on error.

  **Call shape [`mpd_new`](../../docs/core_catalog/bindings/number.lm2#L10985):**

  ```lm2
  number\decimal\mpdecimal\new(input_ctx)
  ```

  **C implementation:** [mpalloc.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-189)

  Source: [mpalloc.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-186) · [mpdecimal.h.in:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-786) · [LMX adapter: number.lm2:10978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a5ecc508be7676bd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy`](../../docs/core_catalog/bindings/number.lm2#L9851)

  Copy a decimal. In case of an error, status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy`](../../docs/core_catalog/bindings/number.lm2#L9851):**

  ```lm2
  number\decimal\mpdecimal\qcopy(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2001)

  Source: [mpdecimal.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1997) · [mpdecimal.h.in:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-438) · [LMX adapter: number.lm2:9839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9b320d3db0ab648d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9861)

  Copy a decimal and set the sign to positive. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9861):**

  ```lm2
  number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2080)

  Source: [mpdecimal.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2075) · [mpdecimal.h.in:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-441) · [LMX adapter: number.lm2:9839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c5a62eca2e305b12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L7943)

  Same as mpd_qcopy, but do not set the result to NaN on failure.

  **Call shape [`mpd_qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L7943):**

  ```lm2
  number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
  ```

  **C implementation:** [mpdecimal.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2020)

  Source: [mpdecimal.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2018) · [mpdecimal.h.in:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-439) · [LMX adapter: number.lm2:7933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7933)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8659fee3d7ef72f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9871)

  Copy a decimal and negate the sign. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9871):**

  ```lm2
  number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
  ```

  **C implementation:** [mpdecimal.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2094)

  Source: [mpdecimal.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2089) · [mpdecimal.h.in:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-442) · [LMX adapter: number.lm2:9839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_75203af1e97af0bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9610)

  Copy a decimal, setting the sign of the first operand to the sign of the second operand. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9610):**

  ```lm2
  number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
  ```

  **C implementation:** [mpdecimal.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2108)

  Source: [mpdecimal.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2103) · [mpdecimal.h.in:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-443) · [LMX adapter: number.lm2:9596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_149f4d77a49a1627).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qncopy`](../../docs/core_catalog/bindings/number.lm2#L10720)

  Return a newly allocated copy of the operand. In case of an error, status is set to MPD_Malloc_error and the return value is NULL.

  **Call shape [`mpd_qncopy`](../../docs/core_catalog/bindings/number.lm2#L10720):**

  ```lm2
  number\decimal\mpdecimal\qncopy(input_a)
  ```

  **C implementation:** [mpdecimal.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2059)

  Source: [mpdecimal.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2054) · [mpdecimal.h.in:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-440) · [LMX adapter: number.lm2:10712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10712)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_19c3ecc32242fd28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew`](../../docs/core_catalog/bindings/number.lm2#L10622)

  Allocate a new decimal with a coefficient of length MPD_MINALLOC. In case of an error the return value is NULL.

  **Call shape [`mpd_qnew`](../../docs/core_catalog/bindings/number.lm2#L10622):**

  ```lm2
  number\decimal\mpdecimal\qnew()
  ```

  **C implementation:** [mpalloc.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-181)

  Source: [mpalloc.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-178) · [mpdecimal.h.in:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-785) · [LMX adapter: number.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10616)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b31e30c78061e850).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10558)

  Allocate a new decimal with a coefficient of length 'nwords'. In case of an error the return value is NULL.

  **Call shape [`mpd_qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10558):**

  ```lm2
  number\decimal\mpdecimal\qnew_size(input_nwords)
  ```

  <a id="worked-capi_745e861197f94930"></a>
  **LMX example · `mpd_qnew_size`**

  Save the address returned by `qnew_size` and check it before accessing the data.

  ```lm2
  address :@number\decimal\mpdecimal\mpd_t number\decimal\mpdecimal\qnew_size(nwords)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [mpalloc.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-152)

  Source: [mpalloc.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-149) · [mpdecimal.h.in:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-787) · [LMX adapter: number.lm2:10552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10552)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_745e861197f94930).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize`](../../docs/core_catalog/bindings/number.lm2#L7815)

  Resize the coefficient. Existing data up to 'nwords' is left untouched. Return 1 on success, 0 otherwise.

  **Call shape [`mpd_qresize`](../../docs/core_catalog/bindings/number.lm2#L7815):**

  ```lm2
  number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Input invariant: MPD_MINALLOC <= result->alloc.

  Case nwords == result->alloc:
  'result' is unchanged. Return 1.

  Case nwords > result->alloc:
  Case realloc success:
  The value of 'result' does not change. Return 1.
  Case realloc failure:
  'result' is NaN, status is updated with MPD_Malloc_error. Return 0.

  Case nwords < result->alloc:
  Case is_static_data or realloc failure [1]:
  'result' is unchanged. Return 1.
  Case realloc success:
  The value of result is undefined (expected). Return 1.

  [1] In that case the old (now oversized) area is still valid.

  </details>

  **C implementation:** [mpdecimal.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-498)

  Source: [mpdecimal.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-473) · [mpdecimal.h.in:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-791) · [LMX adapter: number.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7803)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_920e4c6e112d2fa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7825)

  Same as mpd_qresize, but the complete coefficient (including the old memory area!) is initialized to zero.

  **Call shape [`mpd_qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7825):**

  ```lm2
  number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
  ```

  **C implementation:** [mpdecimal.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-543)

  Source: [mpdecimal.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-540) · [mpdecimal.h.in:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-792) · [LMX adapter: number.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7803)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3a751992f1d4af59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\radix`](../../docs/core_catalog/bindings/number.lm2#L10613)

  Radix

  **Call shape [`mpd_radix`](../../docs/core_catalog/bindings/number.lm2#L10613):**

  ```lm2
  number\decimal\mpdecimal\radix()
  ```

  **C implementation:** [mpdecimal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-398)

  Source: [mpdecimal.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-396) · [mpdecimal.h.in:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-719) · [LMX adapter: number.lm2:10607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f065b1982630f0cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\realloc`](../../docs/core_catalog/bindings/number.lm2#L6889)

  realloc with overflow checking

  **Call shape [`mpd_realloc`](../../docs/core_catalog/bindings/number.lm2#L6889):**

  ```lm2
  number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
  ```

  **C implementation:** [mpalloc.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-109)

  Source: [mpalloc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-107) · [mpdecimal.h.in:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-782) · [LMX adapter: number.lm2:6878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7432ef6918014c08).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize`](../../docs/core_catalog/bindings/number.lm2#L7789)

  **Call shape [`mpd_resize`](../../docs/core_catalog/bindings/number.lm2#L7789):**

  ```lm2
  number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
  ```

  **C implementation:** [mpdecimal.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-588)

  Source: [mpdecimal.h.in:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-795) · [LMX adapter: number.lm2:7778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7778) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7778)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_01ef105f22ef7c50).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7798)

  **Call shape [`mpd_resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7798):**

  ```lm2
  number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
  ```

  **C implementation:** [mpdecimal.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-599)

  Source: [mpdecimal.h.in:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-796) · [LMX adapter: number.lm2:7778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7778) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7778)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_887ddb8c87d29948).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10516)

  struct hack malloc with overflow checking

  **Call shape [`mpd_sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10516):**

  ```lm2
  number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
  ```

  **C implementation:** [mpalloc.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-131)

  Source: [mpalloc.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-129) · [mpdecimal.h.in:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-783) · [LMX adapter: number.lm2:10508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff500135bebfbb6d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7284)

  Space needed to represent an integer mpd_t in base 'base'.

  **Call shape [`mpd_sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7284):**

  ```lm2
  number\decimal\mpdecimal\sizeinbase(input_a input_base)
  ```

  **C implementation:** [mpdecimal.c:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8225)

  Source: [mpdecimal.c:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8223) · [mpdecimal.h.in:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-533) · [LMX adapter: number.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ec944a3a3d0217e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L10933)

  Return number of trailing zeros. No errors are possible.

  **Call shape [`mpd_trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L10933):**

  ```lm2
  number\decimal\mpdecimal\trail_zeros(input_dec)
  ```

  **C implementation:** [mpdecimal.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-927)

  Source: [mpdecimal.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-925) · [mpdecimal.h.in:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-726) · [LMX adapter: number.lm2:10919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d473c0bb2cc674ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L11017)

  **Call shape [`mpd_validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L11017):**

  ```lm2
  number\decimal\mpdecimal\validate_lconv(input_spec)
  ```

  **C implementation:** [io.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-767)

  Source: [mpdecimal.h.in:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-372) · [LMX adapter: number.lm2:11011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11011) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:11011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11011)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3f01da1f9709f10c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\version`](../../docs/core_catalog/bindings/number.lm2#L10604)

  **Call shape [`mpd_version`](../../docs/core_catalog/bindings/number.lm2#L10604):**

  ```lm2
  number\decimal\mpdecimal\version()
  ```

  **C implementation:** [mpdecimal.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-129)

  Source: [mpdecimal.h.in:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-76) · [LMX adapter: number.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e8ef50354fd09630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\word_digits`](../../docs/core_catalog/bindings/number.lm2#L10595)

  Digits in a word, primarily useful for the most significant word.

  **Call shape [`mpd_word_digits`](../../docs/core_catalog/bindings/number.lm2#L10595):**

  ```lm2
  number\decimal\mpdecimal\word_digits(input_word)
  ```

  **C implementation — source variants:** [mpdecimal.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-142) · [mpdecimal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-179)

  Source: [mpdecimal.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-140) · [mpdecimal.h.in:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-682) · [LMX adapter: number.lm2:10581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d105d3542d797f06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="example-capi_f065b1982630f0cd"></a>
#### LMX example · `mpd_radix`

How much does a digit 1 contribute two places to the left of the units place? Ask mpdecimal for its radix.

```lm2
HundredsPlace:
    return: long
    run:
        base :long number\decimal\mpdecimal\radix()
        return: base * base
```

The radix is 10. Moving left twice multiplies the place value by 10 twice, giving 100.

[`mpd_radix`](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f065b1982630f0cd) · [Reference inputs](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L57)

**Practical examples**

- [Rounding a monetary amount to cents](../../docs/core_catalog/bindings/help/base_mpdecimal.md#scenario-more_science_round_money_to_cents)

<a id="family-decimal128"></a>
### decimal128 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5323)

  **Call shape [`decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5323):**

  ```lm2
  number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

  Source: [decQuad.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-144) · [LMX adapter: number.lm2:5309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5309) · [decBasic.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_311a1f9e2d2060e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5329)

  **Call shape [`decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5329):**

  ```lm2
  number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

  Source: [decQuad.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-145) · [LMX adapter: number.lm2:5309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5309) · [decBasic.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_43990465891fc55e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5335)

  **Call shape [`decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5335):**

  ```lm2
  number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
  ```

  **C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

  Source: [decQuad.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-146) · [LMX adapter: number.lm2:5309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5309) · [decBasic.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c4d90fb21ebffe82).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6138)

  **Call shape [`decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6138):**

  ```lm2
  number\decimal\decnumber\decQuadDigits(input_arg1)
  ```

  **C implementation:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  Source: [decQuad.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-152) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6133) · [decBasic.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1614b84cbfc18272).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6214)

  **Call shape [`decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6214):**

  ```lm2
  number\decimal\decnumber\decQuadRadix(input_arg1)
  ```

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decQuad.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-167) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6133) · [decCommon.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_588137a24a5c4945).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L5951)

  **Call shape [`decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L5951):**

  ```lm2
  number\decimal\decnumber\decQuadVersion()
  ```

  <a id="worked-capi_711a0c6df7239916"></a>
  **LMX example · `decQuadVersion`**

  Save the address returned by `decQuadVersion` and check it before accessing the data.

  ```lm2
  const: address :@char number\decimal\decnumber\decQuadVersion()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decQuad.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-169) · [LMX adapter: number.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_711a0c6df7239916).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6234)

  Non-computational

  **Call shape [`decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6234):**

  ```lm2
  number\decimal\decnumber\decSingleRadix(input_arg1)
  ```

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decSingle.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-76) · [LMX adapter: number.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6228) · [decSingle.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-77) · [LMX adapter: number.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_795af580c465a8b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L5956)

  **Call shape [`decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L5956):**

  ```lm2
  number\decimal\decnumber\decSingleVersion()
  ```

  <a id="worked-capi_d3220ab9fa421e28"></a>
  **LMX example · `decSingleVersion`**

  Save the address returned by `decSingleVersion` and check it before accessing the data.

  ```lm2
  const: address :@char number\decimal\decnumber\decSingleVersion()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decSingle.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-78) · [LMX adapter: number.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d3220ab9fa421e28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
