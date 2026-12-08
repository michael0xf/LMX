# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Prepare the context before calculating: choose precision, exponent limits, rounding and error handling. After an operation, read accumulated status flags, save them or clear them before the next calculation sequence.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3549) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6833) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | For `decContext*`, the context being modified/read. In `TestSavedStatus`, previously saved flags. |
| `arg2`, `arg3` | Mask/saved flags; `RestoreStatus` takes the value in `arg2` and mask in `arg3`. For `Default`, `arg2` selects a standard settings set. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6348)

  **Call shape [`decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6348):**

  ```lm2
  number\decimal\decnumber\decContextZeroStatus(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-433)

  Source: [decContext.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L252) · [decContext.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8f521121c6d065f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4308)

  decContext routines

  **Call shape [`decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4308):**

  ```lm2
  number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-54)

  Source: [decContext.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L236) · [decContext.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e168a2c7676bcdcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4295)

  **Call shape [`decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4295):**

  ```lm2
  number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72)

  Source: [decContext.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L238) · [decContext.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b25d302a4f4d2d32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4351)

  **Call shape [`decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4351):**

  ```lm2
  number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165)

  Source: [decContext.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L241) · [decContext.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_59fc33ed9502cdf6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4331)

  **Call shape [`decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4331):**

  ```lm2
  number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182)

  Source: [decContext.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L242) · [decContext.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_064ff5fc33edb5ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6424)

  **Call shape [`decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6424):**

  ```lm2
  number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407)

  Source: [decContext.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L250) · [decContext.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_29b390a260c00729).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4337)

  **Call shape [`decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4337):**

  ```lm2
  number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decContext.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421)

  Source: [decContext.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L251) · [decContext.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fe75137035c1e9cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="example-capi_29b390a260c00729"></a>
#### Call template: `number\decimal\decContextTestSavedStatus`

Check whether a saved status word contains any bits selected by a mask.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        uint32_t: arg1
        uint32_t: arg2
        return: uint32_t
        run:
            return: number\decimal\decContextTestSavedStatus(arg1 arg2)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `5` — Saved status bitset. |
| `arg2` | `1` — Mask selecting the low bit. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="family-decimal64"></a>
### decimal64 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4460)

  **Call shape [`decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4460):**

  ```lm2
  number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

  Source: [decDouble.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L122) · [decBasic.c:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_62b186fcc3abcae4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4466)

  **Call shape [`decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4466):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

  Source: [decDouble.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L123) · [decBasic.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_29bc7fb87f8142ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4472)

  **Call shape [`decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4472):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

  Source: [decDouble.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L124) · [decBasic.c:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7bf8ed02a46de527).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6086)

  **Call shape [`decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6086):**

  ```lm2
  number\decimal\decnumber\decDoubleDigits(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  Source: [decDouble.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L130) · [decBasic.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_7d69e9d849e87b9c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6161)

  **Call shape [`decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6161):**

  ```lm2
  number\decimal\decnumber\decDoubleRadix(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decDouble.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L145) · [decCommon.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_20fbfc867f74baea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L6012)

  **Call shape [`decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L6012):**

  ```lm2
  number\decimal\decnumber\decDoubleVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decDouble.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L147)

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

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4877)

  **Call shape [`decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4877):**

  ```lm2
  number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3350)

  Source: [decNumber.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L153) · [decNumber.c:3342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_567ad1de010d57de).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4883)

  **Call shape [`decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4883):**

  ```lm2
  number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3390)

  Source: [decNumber.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L154) · [decNumber.c:3383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a86896751c0e88c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4889)

  **Call shape [`decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4889):**

  ```lm2
  number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decNumber.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3411)

  Source: [decNumber.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L155) · [decNumber.c:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3404)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3b45f7cde7459643).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L6017)

  **Call shape [`decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L6017):**

  ```lm2
  number\decimal\decnumber\decNumberVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [decNumber.c:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3573)

  Source: [decNumber.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3ce24317240c3f25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\alloc`](../../docs/core_catalog/bindings/number.lm2#L10425)

  malloc with overflow checking

  **Call shape [`mpd_alloc`](../../docs/core_catalog/bindings/number.lm2#L10425):**

  ```lm2
  number\decimal\mpdecimal\alloc(input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-81)

  Source: [mpalloc.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L79) · [mpdecimal.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b44749eaae8e04f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\basiccontext`](../../docs/core_catalog/bindings/number.lm2#L10935)

  **Call shape [`mpd_basiccontext`](../../docs/core_catalog/bindings/number.lm2#L10935):**

  ```lm2
  number\decimal\mpdecimal\basiccontext(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [context.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-114)

  Source: [mpdecimal.h.in:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1fa56f95eb64471d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\calloc`](../../docs/core_catalog/bindings/number.lm2#L10432)

  calloc with overflow checking

  **Call shape [`mpd_calloc`](../../docs/core_catalog/bindings/number.lm2#L10432):**

  ```lm2
  number\decimal\mpdecimal\calloc(input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-95)

  Source: [mpalloc.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L93) · [mpdecimal.h.in:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c6b7d5595383d43f).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11076)

  emulate calloc if it is not available

  **Call shape [`mpd_callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11076):**

  ```lm2
  number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-56)

  Source: [mpalloc.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L54) · [mpdecimal.h.in:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bedc06eac1fdc8ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\clear_flags`](../../docs/core_catalog/bindings/number.lm2#L10977)

  Clear flags, preserving memory attributes.

  **Call shape [`mpd_clear_flags`](../../docs/core_catalog/bindings/number.lm2#L10977):**

  ```lm2
  number\decimal\mpdecimal\clear_flags(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-725)

  Source: [mpdecimal.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L723) · [mpdecimal.h.in:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3ab4989bee4c367e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy`](../../docs/core_catalog/bindings/number.lm2#L9595)

  **Call shape [`mpd_copy`](../../docs/core_catalog/bindings/number.lm2#L9595):**

  ```lm2
  number\decimal\mpdecimal\copy(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332)

  Source: [mpdecimal.h.in:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582) · [mpsignal.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b98bc7f7cfa2925c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9604)

  **Call shape [`mpd_copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9604):**

  ```lm2
  number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347)

  Source: [mpdecimal.h.in:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584) · [mpsignal.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c9321b91f625da4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_flags`](../../docs/core_catalog/bindings/number.lm2#L7915)

  Copy flags, preserving memory attributes of result.

  **Call shape [`mpd_copy_flags`](../../docs/core_catalog/bindings/number.lm2#L7915):**

  ```lm2
  number\decimal\mpdecimal\copy_flags(input_result input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-740)

  Source: [mpdecimal.c:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L738) · [mpdecimal.h.in:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3e9e565af4d31c34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9613)

  **Call shape [`mpd_copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9613):**

  ```lm2
  number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpsignal.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356)

  Source: [mpdecimal.h.in:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585) · [mpsignal.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_547d9548bddad85a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L10941)

  **Call shape [`mpd_defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L10941):**

  ```lm2
  number\decimal\mpdecimal\defaultcontext(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [context.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-100)

  Source: [mpdecimal.h.in:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_65243e90af971d6b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\del`](../../docs/core_catalog/bindings/number.lm2#L10968)

  Free a decimal

  **Call shape [`mpd_del`](../../docs/core_catalog/bindings/number.lm2#L10968):**

  ```lm2
  number\decimal\mpdecimal\del(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-463)

  Source: [mpdecimal.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L461) · [mpdecimal.h.in:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_61aef8140fda7f80).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L10915)

  **Call shape [`mpd_dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L10915):**

  ```lm2
  number\decimal\mpdecimal\dflt_traphandler(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [context.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-36)

  Source: [mpdecimal.h.in:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_89dbb5502f148d02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etiny`](../../docs/core_catalog/bindings/number.lm2#L10632)

  Etiny

  **Call shape [`mpd_etiny`](../../docs/core_catalog/bindings/number.lm2#L10632):**

  ```lm2
  number\decimal\mpdecimal\etiny(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-208)

  Source: [mpdecimal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L206) · [mpdecimal.h.in:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4d622cdac52ff6a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etop`](../../docs/core_catalog/bindings/number.lm2#L10639)

  Etop: used for folding down in IEEE clamping

  **Call shape [`mpd_etop`](../../docs/core_catalog/bindings/number.lm2#L10639):**

  ```lm2
  number\decimal\mpdecimal\etop(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-215)

  Source: [mpdecimal.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L213) · [mpdecimal.h.in:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9af891476ec58b63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\init`](../../docs/core_catalog/bindings/number.lm2#L7359)

  **Call shape [`mpd_init`](../../docs/core_catalog/bindings/number.lm2#L7359):**

  ```lm2
  number\decimal\mpdecimal\init(input_ctx input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [context.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-67)

  Source: [mpdecimal.h.in:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a6f52e7342ecca20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsd`](../../docs/core_catalog/bindings/number.lm2#L10549)

  least significant digit of a word

  **Call shape [`mpd_lsd`](../../docs/core_catalog/bindings/number.lm2#L10549):**

  ```lm2
  number\decimal\mpdecimal\lsd(input_word)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-240)

  Source: [mpdecimal.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L238) · [mpdecimal.h.in:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_acb9bf6efca24a86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msd`](../../docs/core_catalog/bindings/number.lm2#L10555)

  most significant digit of a word

  **Call shape [`mpd_msd`](../../docs/core_catalog/bindings/number.lm2#L10555):**

  ```lm2
  number\decimal\mpdecimal\msd(input_word)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-230)

  Source: [mpdecimal.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L228) · [mpdecimal.h.in:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_751febe7d1019078).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msword`](../../docs/core_catalog/bindings/number.lm2#L10887)

  Most significant word

  **Call shape [`mpd_msword`](../../docs/core_catalog/bindings/number.lm2#L10887):**

  ```lm2
  number\decimal\mpdecimal\msword(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-222)

  Source: [mpdecimal.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L220) · [mpdecimal.h.in:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e04b279200f89c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\new`](../../docs/core_catalog/bindings/number.lm2#L10926)

  Allocate new decimal. Caller can check for NULL or MPD_Malloc_error. Raises on error.

  **Call shape [`mpd_new`](../../docs/core_catalog/bindings/number.lm2#L10926):**

  ```lm2
  number\decimal\mpdecimal\new(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-189)

  Source: [mpalloc.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L186) · [mpdecimal.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a5ecc508be7676bd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy`](../../docs/core_catalog/bindings/number.lm2#L9777)

  Copy a decimal. In case of an error, status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy`](../../docs/core_catalog/bindings/number.lm2#L9777):**

  ```lm2
  number\decimal\mpdecimal\qcopy(input_result input_a input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2001)

  Source: [mpdecimal.c:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1997) · [mpdecimal.h.in:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9b320d3db0ab648d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9787)

  Copy a decimal and set the sign to positive. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9787):**

  ```lm2
  number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2080)

  Source: [mpdecimal.c:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2075) · [mpdecimal.h.in:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c5a62eca2e305b12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L7904)

  Same as mpd_qcopy, but do not set the result to NaN on failure.

  **Call shape [`mpd_qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L7904):**

  ```lm2
  number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2020)

  Source: [mpdecimal.c:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2018) · [mpdecimal.h.in:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8659fee3d7ef72f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9797)

  Copy a decimal and negate the sign. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9797):**

  ```lm2
  number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2094)

  Source: [mpdecimal.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2089) · [mpdecimal.h.in:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_75203af1e97af0bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9540)

  Copy a decimal, setting the sign of the first operand to the sign of the second operand. In case of an error, the status is set to MPD_Malloc_error.

  **Call shape [`mpd_qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9540):**

  ```lm2
  number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2108)

  Source: [mpdecimal.c:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2103) · [mpdecimal.h.in:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_149f4d77a49a1627).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qncopy`](../../docs/core_catalog/bindings/number.lm2#L10694)

  Return a newly allocated copy of the operand. In case of an error, status is set to MPD_Malloc_error and the return value is NULL.

  **Call shape [`mpd_qncopy`](../../docs/core_catalog/bindings/number.lm2#L10694):**

  ```lm2
  number\decimal\mpdecimal\qncopy(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2059)

  Source: [mpdecimal.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2054) · [mpdecimal.h.in:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_19c3ecc32242fd28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew`](../../docs/core_catalog/bindings/number.lm2#L10598)

  Allocate a new decimal with a coefficient of length MPD_MINALLOC. In case of an error the return value is NULL.

  **Call shape [`mpd_qnew`](../../docs/core_catalog/bindings/number.lm2#L10598):**

  ```lm2
  number\decimal\mpdecimal\qnew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mpalloc.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-181)

  Source: [mpalloc.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L178) · [mpdecimal.h.in:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b31e30c78061e850).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10508)

  Allocate a new decimal with a coefficient of length 'nwords'. In case of an error the return value is NULL.

  **Call shape [`mpd_qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10508):**

  ```lm2
  number\decimal\mpdecimal\qnew_size(input_nwords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-152)

  Source: [mpalloc.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L149) · [mpdecimal.h.in:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_745e861197f94930).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize`](../../docs/core_catalog/bindings/number.lm2#L7784)

  Resize the coefficient. Existing data up to 'nwords' is left untouched. Return 1 on success, 0 otherwise.

  **Call shape [`mpd_qresize`](../../docs/core_catalog/bindings/number.lm2#L7784):**

  ```lm2
  number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-498)

  Source: [mpdecimal.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L473) · [mpdecimal.h.in:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_920e4c6e112d2fa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7792)

  Same as mpd_qresize, but the complete coefficient (including the old memory area!) is initialized to zero.

  **Call shape [`mpd_qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7792):**

  ```lm2
  number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-543)

  Source: [mpdecimal.c:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L540) · [mpdecimal.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3a751992f1d4af59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\radix`](../../docs/core_catalog/bindings/number.lm2#L10589)

  Radix

  **Call shape [`mpd_radix`](../../docs/core_catalog/bindings/number.lm2#L10589):**

  ```lm2
  number\decimal\mpdecimal\radix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mpdecimal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-398)

  Source: [mpdecimal.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L396) · [mpdecimal.h.in:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f065b1982630f0cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\realloc`](../../docs/core_catalog/bindings/number.lm2#L6900)

  realloc with overflow checking

  **Call shape [`mpd_realloc`](../../docs/core_catalog/bindings/number.lm2#L6900):**

  ```lm2
  number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-109)

  Source: [mpalloc.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L107) · [mpdecimal.h.in:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7432ef6918014c08).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize`](../../docs/core_catalog/bindings/number.lm2#L7761)

  **Call shape [`mpd_resize`](../../docs/core_catalog/bindings/number.lm2#L7761):**

  ```lm2
  number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-588)

  Source: [mpdecimal.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_01ef105f22ef7c50).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7769)

  **Call shape [`mpd_resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7769):**

  ```lm2
  number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-599)

  Source: [mpdecimal.h.in:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_887ddb8c87d29948).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10446)

  struct hack malloc with overflow checking

  **Call shape [`mpd_sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10446):**

  ```lm2
  number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpalloc.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-131)

  Source: [mpalloc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L129) · [mpdecimal.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff500135bebfbb6d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7267)

  Space needed to represent an integer mpd_t in base 'base'.

  **Call shape [`mpd_sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7267):**

  ```lm2
  number\decimal\mpdecimal\sizeinbase(input_a input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8225)

  Source: [mpdecimal.c:8223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8223) · [mpdecimal.h.in:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ec944a3a3d0217e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L10877)

  Return number of trailing zeros. No errors are possible.

  **Call shape [`mpd_trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L10877):**

  ```lm2
  number\decimal\mpdecimal\trail_zeros(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpdecimal.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-927)

  Source: [mpdecimal.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L925) · [mpdecimal.h.in:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d473c0bb2cc674ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L10958)

  **Call shape [`mpd_validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L10958):**

  ```lm2
  number\decimal\mpdecimal\validate_lconv(input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [io.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-767)

  Source: [mpdecimal.h.in:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3f01da1f9709f10c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\version`](../../docs/core_catalog/bindings/number.lm2#L10580)

  **Call shape [`mpd_version`](../../docs/core_catalog/bindings/number.lm2#L10580):**

  ```lm2
  number\decimal\mpdecimal\version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mpdecimal.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-129)

  Source: [mpdecimal.h.in:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e8ef50354fd09630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\word_digits`](../../docs/core_catalog/bindings/number.lm2#L10571)

  Digits in a word, primarily useful for the most significant word.

  **Call shape [`mpd_word_digits`](../../docs/core_catalog/bindings/number.lm2#L10571):**

  ```lm2
  number\decimal\mpdecimal\word_digits(input_word)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mpdecimal.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-142) · [mpdecimal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-179)

  Source: [mpdecimal.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L140) · [mpdecimal.h.in:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d105d3542d797f06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="example-capi_f065b1982630f0cd"></a>
#### Example: `number\decimal\radix`

Query the arithmetic radix.

```lm2
Examples:
    usage:
        return: long
        run:
            return: number\decimal\radix()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_mpdecimal\Examples\usage\run()
```

The check expects the native result: `10`.

[LMX example](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L45) · [LMX test](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L57)

Test execution status: `NOT_RUN`.

<a id="family-decimal128"></a>
### decimal128 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5406)

  **Call shape [`decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5406):**

  ```lm2
  number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

  Source: [decQuad.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L144) · [decBasic.c:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_311a1f9e2d2060e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5412)

  **Call shape [`decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5412):**

  ```lm2
  number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

  Source: [decQuad.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L145) · [decBasic.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_43990465891fc55e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5418)

  **Call shape [`decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5418):**

  ```lm2
  number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

  Source: [decQuad.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L146) · [decBasic.c:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c4d90fb21ebffe82).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6210)

  **Call shape [`decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6210):**

  ```lm2
  number\decimal\decnumber\decQuadDigits(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

  Source: [decQuad.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L152) · [decBasic.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1614b84cbfc18272).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6285)

  **Call shape [`decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6285):**

  ```lm2
  number\decimal\decnumber\decQuadRadix(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decQuad.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L167) · [decCommon.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_588137a24a5c4945).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L6022)

  **Call shape [`decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L6022):**

  ```lm2
  number\decimal\decnumber\decQuadVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decQuad.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_711a0c6df7239916).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6305)

  Non-computational

  **Call shape [`decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6305):**

  ```lm2
  number\decimal\decnumber\decSingleRadix(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

  Source: [decSingle.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L76) · [decSingle.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_795af580c465a8b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L6027)

  **Call shape [`decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L6027):**

  ```lm2
  number\decimal\decnumber\decSingleVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

  Source: [decSingle.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d3220ab9fa421e28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
