# Decimal arithmetic

Decimal arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

A decimal value stores a coefficient and a power of ten. Its context specifies precision, rounding and error status. Fixed decimal32/64/128 formats and values with configurable precision use distinct operation families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3674) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6937) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Conversion and formatting](number-decimal--conversion.en.md) | 202 |
| [Comparison and number classification](number-decimal--comparison.en.md) | 127 |
| [Arithmetic](number-decimal--arithmetic.en.md) | 114 |
| [Contexts, memory and diagnostics](number-decimal--context.en.md) | 64 |

## Contents

- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Powers, roots and special functions](#purpose-transcendental)
- [Divisibility, primes and combinatorics](#purpose-number-theory)

<a id="purpose-bits"></a>
## Bit operations and shifts


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4616)

  **Call shape [`decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4616):**

  ```lm2
  number\decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

  Source: [decDouble.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-85) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_357b00c9585bd4e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4705)

  **Call shape [`decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4705):**

  ```lm2
  number\decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_be3fc3537f6277f1"></a>
  **LMX example · `decDoubleOr`**

  Save the address returned by `decDoubleOr` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleOr(inputDecDouble1 inputDecDouble2 inputDecDouble3 inputDecContext4)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

  Source: [decDouble.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-100) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2836)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_be3fc3537f6277f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4739)

  **Call shape [`decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4739):**

  ```lm2
  number\decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

  Source: [decDouble.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-106) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_09d907b2cee53d4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4756)

  **Call shape [`decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4756):**

  ```lm2
  number\decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

  Source: [decDouble.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-108) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cf71b2fc203e3324).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4772)

  **Call shape [`decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4772):**

  ```lm2
  number\decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

  Source: [decDouble.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-112) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_999abc65b468d894).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `n` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L5034)

  **Call shape [`decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L5034):**

  ```lm2
  number\decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-785)

  Source: [decNumber.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-112) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-775)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2e6cb7f0575570e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5149)

  **Call shape [`decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5149):**

  ```lm2
  number\decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1800)

  Source: [decNumber.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-132) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1790)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bfb4210f117dca8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5212)

  **Call shape [`decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5212):**

  ```lm2
  number\decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2450)

  Source: [decNumber.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-140) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2431)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cc5de99d11fa0720).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5233)

  **Call shape [`decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5233):**

  ```lm2
  number\decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2672)

  Source: [decNumber.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-143) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_739abe9e8a50b74a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5249)

  **Call shape [`decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5249):**

  ```lm2
  number\decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3232)

  Source: [decNumber.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-148) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_acf919a920a6d31c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\and`](../../docs/core_catalog/bindings/number.lm2#L9520)

  **Call shape [`mpd_and`](../../docs/core_catalog/bindings/number.lm2#L9520):**

  ```lm2
  number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-324)

  Source: [mpdecimal.h.in:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-581) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_76fc50d7bdb2d43c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\or`](../../docs/core_catalog/bindings/number.lm2#L9604)

  **Call shape [`mpd_or`](../../docs/core_catalog/bindings/number.lm2#L9604):**

  ```lm2
  number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-390)

  Source: [mpdecimal.h.in:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-589) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1bc23dd33b6e319e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L9103)

  Logical And

  **Call shape [`mpd_qand`](../../docs/core_catalog/bindings/number.lm2#L9103):**

  ```lm2
  number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2679)

  Source: [mpdecimal.c:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2677) · [mpdecimal.h.in:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-445) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4f79ca6e450aac40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L8753)

  Logical Xor

  **Call shape [`mpd_qinvert`](../../docs/core_catalog/bindings/number.lm2#L8753):**

  ```lm2
  number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2802)

  Source: [mpdecimal.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2800) · [mpdecimal.h.in:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-446) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3ebf7c4fd9cc377).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L9200)

  Logical Or

  **Call shape [`mpd_qor`](../../docs/core_catalog/bindings/number.lm2#L9200):**

  ```lm2
  number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2870)

  Source: [mpdecimal.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2868) · [mpdecimal.h.in:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-448) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_488391b1388b7c4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L9227)

  Rotate the coefficient of 'a' by 'b' digits. 'b' must be an integer with exponent 0.

  **Call shape [`mpd_qrotate`](../../docs/core_catalog/bindings/number.lm2#L9227):**

  ```lm2
  number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2966)

  Source: [mpdecimal.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2961) · [mpdecimal.h.in:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-453) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c9a9330bfe182707).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L9257)

  Same as mpd_shiftn(), but the shift is specified by the decimal b, which must be an integer with a zero exponent. Infinities remain infinities.

  **Call shape [`mpd_qshift`](../../docs/core_catalog/bindings/number.lm2#L9257):**

  ```lm2
  number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3144)

  Source: [mpdecimal.c:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3139) · [mpdecimal.h.in:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-457) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c8c308eeae705e29).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8530)

  Shift the coefficient of the operand to the left, no check for specials. Both operands may be the same pointer. If the result length has to be increased, mpd_qresize() might fail with MPD_Malloc_error.

  **Call shape [`mpd_qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8530):**

  ```lm2
  number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
  ```

  **C implementation:** [mpdecimal.c:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2503)

  Source: [mpdecimal.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2497) · [mpdecimal.h.in:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-454) · [LMX adapter: number.lm2:8514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_658f87de6557b09a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8395)

  Shift the coefficient by n digits, positive n is a left shift. In the case of a left shift, the result is decapitated to fit the context precision. If you don't want that, use mpd_shiftl().

  **Call shape [`mpd_qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8395):**

  ```lm2
  number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3112)

  Source: [mpdecimal.c:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3106) · [mpdecimal.h.in:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-458) · [LMX adapter: number.lm2:8377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8eeb727359cdd77d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8551)

  Shift the coefficient of the operand to the right, no check for specials. Both operands may be the same pointer. Returns the rounding indicator to be used by mpd_rnd_incr(). If the result length has to be increased, mpd_qcopy() or mpd_qresize() might fail with MPD_Malloc_error. In those cases, MPD_UINT_MAX is returned.

  **Call shape [`mpd_qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8551):**

  ```lm2
  number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
  ```

  **C implementation:** [mpdecimal.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2630)

  Source: [mpdecimal.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2622) · [mpdecimal.h.in:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-455) · [LMX adapter: number.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4f304f75db6656d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7793)

  Inplace shift of the coefficient to the right, no check for specials. Returns the rounding indicator for mpd_rnd_incr(). The function cannot fail.

  **Call shape [`mpd_qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7793):**

  ```lm2
  number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
  ```

  <a id="worked-capi_749f22bbac3b28ab"></a>
  **LMX example · `mpd_qshiftr_inplace`**

  Collect the inputs of `qshiftr_inplace` in one method description.

  ```lm2
  ReadQshiftrInplace:
      @number\decimal\mpdecimal\mpd_t: givenResult
      number\decimal\mpdecimal\mpd_ssize_t: n
      return: number\decimal\mpdecimal\mpd_uint_t
      run:
          return: number\decimal\mpdecimal\qshiftr_inplace(givenResult n)
  ```

  Calling `run` yields a `mpd_uint_t` value that another method of the same input type can receive.

  **C implementation:** [mpdecimal.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2593)

  Source: [mpdecimal.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2587) · [mpdecimal.h.in:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-456) · [LMX adapter: number.lm2:7783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_749f22bbac3b28ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L9287)

  Logical Xor

  **Call shape [`mpd_qxor`](../../docs/core_catalog/bindings/number.lm2#L9287):**

  ```lm2
  number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3189)

  Source: [mpdecimal.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3187) · [mpdecimal.h.in:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-450) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf938dd69d1ba55e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L9627)

  **Call shape [`mpd_rotate`](../../docs/core_catalog/bindings/number.lm2#L9627):**

  ```lm2
  number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-398)

  Source: [mpdecimal.h.in:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-590) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c5c5029b23f8741e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L9649)

  **Call shape [`mpd_shift`](../../docs/core_catalog/bindings/number.lm2#L9649):**

  ```lm2
  number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-441)

  Source: [mpdecimal.h.in:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-595) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ebbd3b7c86b18cb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L8498)

  **Call shape [`mpd_shiftl`](../../docs/core_catalog/bindings/number.lm2#L8498):**

  ```lm2
  number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
  ```

  **C implementation:** [mpsignal.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-414)

  Source: [mpdecimal.h.in:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-592) · [LMX adapter: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8485) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_73d0eed52429178c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L8509)

  **Call shape [`mpd_shiftn`](../../docs/core_catalog/bindings/number.lm2#L8509):**

  ```lm2
  number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
  ```

  **C implementation:** [mpsignal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-433)

  Source: [mpdecimal.h.in:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-594) · [LMX adapter: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8485) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_955eea628b7a2a13).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L8481)

  **Call shape [`mpd_shiftr`](../../docs/core_catalog/bindings/number.lm2#L8481):**

  ```lm2
  number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
  ```

  **C implementation:** [mpsignal.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-422)

  Source: [mpdecimal.h.in:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-593) · [LMX adapter: number.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8467) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8af0624450a22123).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L9673)

  **Call shape [`mpd_xor`](../../docs/core_catalog/bindings/number.lm2#L9673):**

  ```lm2
  number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-449)

  Source: [mpdecimal.h.in:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-596) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_89c6527768ba62f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5575)

  **Call shape [`decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5575):**

  ```lm2
  number\decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

  Source: [decQuad.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-107) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fa5d03c11c12a315).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5664)

  **Call shape [`decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5664):**

  ```lm2
  number\decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_6c0bc4e5740f232e"></a>
  **LMX example · `decQuadOr`**

  Save the address returned by `decQuadOr` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadOr(inputDecQuad1 inputDecQuad2 inputDecQuad3 inputDecContext4)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

  Source: [decQuad.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-122) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2836)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6c0bc4e5740f232e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5698)

  **Call shape [`decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5698):**

  ```lm2
  number\decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

  Source: [decQuad.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-128) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_37b0235df8bc1f0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5715)

  **Call shape [`decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5715):**

  ```lm2
  number\decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

  Source: [decQuad.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-130) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ae02991fab6799dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5731)

  **Call shape [`decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5731):**

  ```lm2
  number\decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

  Source: [decQuad.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-134) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_461056df52e78387).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="purpose-rounding"></a>
## Rounding and precision


<a id="family-decimal64-2"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4527)

  Copies

  **Call shape [`decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4527):**

  ```lm2
  number\decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2eca16938b6c5ecc"></a>
  **LMX example · `decDoubleCanonical`**

  Save the address returned by `decDoubleCanonical` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleCanonical(inputDecDouble1 inputDecDouble2)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

  Source: [decDouble.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-120) · [LMX adapter: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decDouble.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-121) · [LMX adapter: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2eca16938b6c5ecc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4815)

  **Call shape [`decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4815):**

  ```lm2
  number\decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

  Source: [decDouble.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-97) · [LMX adapter: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6824f6a902c4f1c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4822)

  **Call shape [`decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4822):**

  ```lm2
  number\decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

  Source: [decDouble.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-98) · [LMX adapter: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1e0dd0d195ca26cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4697)

  **Call shape [`decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4697):**

  ```lm2
  number\decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

  Source: [decDouble.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-99) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d9fbfde0fb537516).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4713)

  **Call shape [`decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4713):**

  ```lm2
  number\decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

  Source: [decDouble.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-102) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_22f2977754e1214a).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4748)

  **Call shape [`decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4748):**

  ```lm2
  number\decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

  Source: [decDouble.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-107) · [LMX adapter: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df6405f224787ee0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L6088)

  **Call shape [`decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L6088):**

  ```lm2
  number\decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal64.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-479)

  Source: [decimal64.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-81) · [LMX adapter: number.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6081) · [decimal64.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-475)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f744584c0028e24c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision-2"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5315)

  **Call shape [`decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5315):**

  ```lm2
  number\decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1656)

  Source: [decNumber.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-157) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_082948a9eee0edb2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5323)

  **Call shape [`decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5323):**

  ```lm2
  number\decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1692)

  Source: [decNumber.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-158) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1686)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c1ee9b1ddce4b60e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5141)

  **Call shape [`decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5141):**

  ```lm2
  number\decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1732)

  Source: [decNumber.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-159) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1ba5712361e6082b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5333)

  Previously known as Normalize

  **Call shape [`decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5333):**

  ```lm2
  number\decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2302)

  Source: [decNumber.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2301) · [decNumber.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-131) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_54acd2e1c82beea8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5171)

  **Call shape [`decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5171):**

  ```lm2
  number\decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2282)

  Source: [decNumber.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-135) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2cbc4fecf54d0ce8).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5202)

  **Call shape [`decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5202):**

  ```lm2
  number\decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2371)

  Source: [decNumber.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-139) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2361)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_676b03d3dc53c651).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5223)

  **Call shape [`decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5223):**

  ```lm2
  number\decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2606)

  Source: [decNumber.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-142) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3243e96508d10282).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6490)

  **Call shape [`decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6490):**

  ```lm2
  number\decimal\decnumber\decNumberTrim(input_arg1)
  ```

  <a id="worked-capi_b489eb12714725c3"></a>
  **LMX example · `decNumberTrim`**

  Save the address returned by `decNumberTrim` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberTrim(inputDecNumber1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decNumber.c:3558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3558)

  Source: [decNumber.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-160) · [LMX adapter: number.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6485) · [decNumber.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b489eb12714725c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L9750)

  **Call shape [`mpd_canonical`](../../docs/core_catalog/bindings/number.lm2#L9750):**

  ```lm2
  number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-341)

  Source: [mpdecimal.h.in:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-583) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0f5a5ffbe62022d2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L9759)

  **Call shape [`mpd_ceil`](../../docs/core_catalog/bindings/number.lm2#L9759):**

  ```lm2
  number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-945)

  Source: [mpdecimal.h.in:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-647) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-945)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1f59d9a8652c9d20).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L10229)

  **Call shape [`mpd_finalize`](../../docs/core_catalog/bindings/number.lm2#L10229):**

  ```lm2
  number\decimal\mpdecimal\finalize(input_result input_ctx)
  ```

  **C implementation:** [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-88)

  Source: [mpdecimal.h.in:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-555) · [LMX adapter: number.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10221) · [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_661fc13c131a8684).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L9804)

  **Call shape [`mpd_floor`](../../docs/core_catalog/bindings/number.lm2#L9804):**

  ```lm2
  number\decimal\mpdecimal\floor(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-937)

  Source: [mpdecimal.h.in:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-646) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ed38237e0b8e590b).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L9868)

  **Call shape [`mpd_next_minus`](../../docs/core_catalog/bindings/number.lm2#L9868):**

  ```lm2
  number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-824)

  Source: [mpdecimal.h.in:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-632) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6ac4f06f9d02a7f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L9877)

  **Call shape [`mpd_next_plus`](../../docs/core_catalog/bindings/number.lm2#L9877):**

  ```lm2
  number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-832)

  Source: [mpdecimal.h.in:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-633) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0d6b603ec2cf368e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L9592)

  **Call shape [`mpd_next_toward`](../../docs/core_catalog/bindings/number.lm2#L9592):**

  ```lm2
  number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-840)

  Source: [mpdecimal.h.in:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-634) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d674b8be1dd7f132).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L8717)

  **Call shape [`mpd_qceil`](../../docs/core_catalog/bindings/number.lm2#L8717):**

  ```lm2
  number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7519)

  Source: [mpdecimal.h.in:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-472) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e5c59dd6791dd0ee).

  **Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7995)

  Finalize all operations.

  **Call shape [`mpd_qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7995):**

  ```lm2
  number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1965)

  Source: [mpdecimal.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1963) · [mpdecimal.h.in:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-434) · [LMX adapter: number.lm2:7983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7983)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b2f41b533db33542).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L8740)

  **Call shape [`mpd_qfloor`](../../docs/core_catalog/bindings/number.lm2#L8740):**

  ```lm2
  number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7502)

  Source: [mpdecimal.h.in:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-471) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_093dd491fc821701).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8824)

  The largest representable number that is smaller than the operand.

  **Call shape [`mpd_qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8824):**

  ```lm2
  number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6286)

  Source: [mpdecimal.c:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6284) · [mpdecimal.h.in:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-481) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b9fecbb7b8cfaf0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8836)

  The smallest representable number that is larger than the operand.

  **Call shape [`mpd_qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8836):**

  ```lm2
  number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6333)

  Source: [mpdecimal.c:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6331) · [mpdecimal.h.in:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-482) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_96d85cd8365ae635).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9185)

  The number closest to the first operand that is in the direction towards the second operand.

  **Call shape [`mpd_qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9185):**

  ```lm2
  number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6383)

  Source: [mpdecimal.c:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6378) · [mpdecimal.h.in:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-483) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e26da8851357f325).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L9213)

  **Call shape [`mpd_qquantize`](../../docs/core_catalog/bindings/number.lm2#L9213):**

  ```lm2
  number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7104)

  Source: [mpdecimal.h.in:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-484) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070) · [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_67cacf9280bf8050).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

  <a id="scenario-more_science_round_money_to_cents"></a>
  **Rounding a monetary amount to cents**

  Round decimal 1.005 to two places. HALF_EVEN rounds an exact midpoint to the nearest value whose final digit is even.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_mpdecimal.lm2"

  RoundMoneyToCents:
      return: int
      run:
          number\decimal\mpdecimal\mpd_context_t: context
          uint32_t: status := 0
          number\decimal\defaultcontext(@context)
          context\prec := 28
          context\round := MpDecimalNative\roundHalfEven()
          context\traps := 0
          @number\decimal\mpdecimal\mpd_t: amount := number\decimal\qnew()
          @number\decimal\mpdecimal\mpd_t: quantum := number\decimal\qnew()
          @number\decimal\mpdecimal\mpd_t: rounded := number\decimal\qnew()
          Standard\assert(amount != 0 && quantum != 0 && rounded != 0)
          number\decimal\qset_string(amount "1.005" @context @status)
          number\decimal\qset_string(quantum "0.01" @context @status)
          Standard\assert(status = 0)
          number\decimal\qquantize(rounded amount quantum @context @status)
          Standard\assert(status = (MpDecimalNative\roundedFlag() | MpDecimalNative\inexactFlag()))
          @char: text := number\decimal\to_sci(rounded 1)
          Standard\assert(text != 0)
          Standard\assert(Standard\strcmp(text "1.00") = 0)
          MpDecimalNative\freeText(text)
          number\decimal\del(rounded)
          number\decimal\del(quantum)
          number\decimal\del(amount)
          Standard\puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact")
          return: 0
  ```

  The result is 1.00. Rounded and Inexact flags show that rounding occurred and changed the value; free the string and decimal objects.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.lm3&lang=en&ref=main#line-1)

- [`number\decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L8859)

  **Call shape [`mpd_qreduce`](../../docs/core_catalog/bindings/number.lm2#L8859):**

  ```lm2
  number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7178)

  Source: [mpdecimal.h.in:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-487) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e485cf6bd2ae63ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L8358)

  Rescale a number so that it has exponent 'exp'. Does not regard context precision, emax, emin, but uses the rounding mode. Special numbers are quietly copied. Restrictions:

  **Call shape [`mpd_qrescale`](../../docs/core_catalog/bindings/number.lm2#L8358):**

  ```lm2
  number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
  result->digits <= MPD_MAX_PREC+1

  </details>

  **C implementation:** [mpdecimal.c:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7403)

  Source: [mpdecimal.c:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7394) · [mpdecimal.h.in:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-485) · [LMX adapter: number.lm2:8340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8340)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c04bca4415f09a4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8373)

  Same as mpd_qrescale, but with relaxed restrictions. The result of this function should only be used for formatting a number and never as input for other operations.

  **Call shape [`mpd_qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8373):**

  ```lm2
  number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
  result->digits <= MPD_MAX_PREC+1

  </details>

  **C implementation:** [mpdecimal.c:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7423)

  Source: [mpdecimal.c:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7414) · [mpdecimal.h.in:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-486) · [LMX adapter: number.lm2:8340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8340)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c39d576f5003d26d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9242)

  b must be an integer with exponent 0 and in the range +-2*(emax + prec). XXX: In my opinion +-(2*emax + prec) would be more sensible. The result is a with the value of b added to its exponent.

  **Call shape [`mpd_qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9242):**

  ```lm2
  number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3042)

  Source: [mpdecimal.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3036) · [mpdecimal.h.in:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-449) · [LMX adapter: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2db6aa67476e26f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8905)

  **Call shape [`mpd_qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8905):**

  ```lm2
  number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7490)

  Source: [mpdecimal.h.in:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-470) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7490)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e49e59c223fd51e0).

  **Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L9616)

  **Call shape [`mpd_quantize`](../../docs/core_catalog/bindings/number.lm2#L9616):**

  ```lm2
  number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-873)

  Source: [mpdecimal.h.in:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-638) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_416c8d6d5b87b32e).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L8463)

  **Call shape [`mpd_rescale`](../../docs/core_catalog/bindings/number.lm2#L8463):**

  ```lm2
  number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
  ```

  **C implementation:** [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-881)

  Source: [mpdecimal.h.in:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-639) · [LMX adapter: number.lm2:8450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8450) · [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e46e832305fff667).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L9638)

  **Call shape [`mpd_scaleb`](../../docs/core_catalog/bindings/number.lm2#L9638):**

  ```lm2
  number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-406)

  Source: [mpdecimal.h.in:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-591) · [LMX adapter: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9494) · [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5d7cba2ff2aa429f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L9933)

  **Call shape [`mpd_trunc`](../../docs/core_catalog/bindings/number.lm2#L9933):**

  ```lm2
  number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-929)

  Source: [mpdecimal.h.in:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-645) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-929)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3dd4a717653dfa48).

  **Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128-2"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5486)

  Copies

  **Call shape [`decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5486):**

  ```lm2
  number\decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_15e59e89f85bcd92"></a>
  **LMX example · `decQuadCanonical`**

  Save the address returned by `decQuadCanonical` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadCanonical(inputDecQuad1 inputDecQuad2)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

  Source: [decQuad.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-142) · [LMX adapter: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decQuad.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-143) · [LMX adapter: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15e59e89f85bcd92).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5774)

  **Call shape [`decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5774):**

  ```lm2
  number\decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

  Source: [decQuad.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-119) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a7f79c395216d5bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5781)

  **Call shape [`decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5781):**

  ```lm2
  number\decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

  Source: [decQuad.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-120) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4187075ba1cd819e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5656)

  **Call shape [`decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5656):**

  ```lm2
  number\decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

  Source: [decQuad.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-121) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b2ff677e0805733).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5672)

  **Call shape [`decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5672):**

  ```lm2
  number\decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

  Source: [decQuad.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-124) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a844711870e55c8d).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5707)

  **Call shape [`decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5707):**

  ```lm2
  number\decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

  Source: [decQuad.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-129) · [LMX adapter: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_acf6f8a4e3440f72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5998)

  **Call shape [`decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5998):**

  ```lm2
  number\decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
  ```

  **C implementation:** [decimal128.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-490)

  Source: [decimal128.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-79) · [LMX adapter: number.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5991) · [decimal128.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9b334bb507d58e49).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1`, `arg2` — In `decimal32Canonical`, `arg1` is the destination number and `arg2` the source number.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L6043)

  **Call shape [`decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L6043):**

  ```lm2
  number\decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_541414a139afa667"></a>
  **LMX example · `decimal32Canonical`**

  Save the address returned by `decimal32Canonical` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decimal32: address := number\decimal\decnumber\decimal32Canonical(inputDecimal321 inputDecimal322)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decimal32.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-417)

  Source: [decimal32.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-79) · [LMX adapter: number.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6036) · [decimal32.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-413)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_541414a139afa667).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp`, `base` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context sets precision, rounding and exponent range. |
| `status` | Destination for completion flags of quiet `mpd_q*` forms. |

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4801)

  **Call shape [`decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4801):**

  ```lm2
  number\decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

  Source: [decDouble.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-90) · [LMX adapter: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_73e65a55969413d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5271)

  **Call shape [`decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5271):**

  ```lm2
  number\decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1036)

  Source: [decNumber.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-119) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_05d2a931888bce6a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5285)

  **Call shape [`decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5285):**

  ```lm2
  number\decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1256)

  Source: [decNumber.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-122) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_60bfa78e4ccbcbfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5292)

  **Call shape [`decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5292):**

  ```lm2
  number\decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1384)

  Source: [decNumber.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-124) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_97204599a58ce902).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5300)

  **Call shape [`decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5300):**

  ```lm2
  number\decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1322)

  Source: [decNumber.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-123) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_35f30280f8353aee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5157)

  **Call shape [`decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5157):**

  ```lm2
  number\decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1937)

  Source: [decNumber.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-134) · [LMX adapter: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1916)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_22b499bf6aa46b1b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5356)

  **Call shape [`decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5356):**

  ```lm2
  number\decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2801)

  Source: [decNumber.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-144) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2734)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_82e239f1c8b7471b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5760)

  **Call shape [`decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5760):**

  ```lm2
  number\decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

  Source: [decQuad.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-112) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3fcdfeb0e19a5415).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L11104)

  Adjusted exponent

  **Call shape [`mpd_adjexp`](../../docs/core_catalog/bindings/number.lm2#L11104):**

  ```lm2
  number\decimal\mpdecimal\adjexp(input_dec)
  ```

  **C implementation:** [mpdecimal.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-201)

  Source: [mpdecimal.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-199) · [mpdecimal.h.in:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-678) · [LMX adapter: number.lm2:11097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11097)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5115331037ec5e03).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L9795)

  **Call shape [`mpd_exp`](../../docs/core_catalog/bindings/number.lm2#L9795):**

  ```lm2
  number\decimal\mpdecimal\exp(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-691)

  Source: [mpdecimal.h.in:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-618) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_911d210cfafc27e6).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10684)

  number of digits in the exponent, undefined for MPD_SSIZE_MIN

  **Call shape [`mpd_exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10684):**

  ```lm2
  number\decimal\mpdecimal\exp_digits(input_exp)
  ```

  <a id="worked-capi_fae44d789ee3a2fa"></a>
  **LMX example · `mpd_exp_digits`**

  Compare the result of `exp_digits` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\decimal\mpdecimal\exp_digits(exp)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Number of digits in the exponent. Not defined for MPD_SSIZE_MIN.

  </details>

  **C implementation:** [mpdecimal.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-257)

  Source: [mpdecimal.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-255) · [mpdecimal.h.in:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-689) · [LMX adapter: number.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fae44d789ee3a2fa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7375)

  **Call shape [`mpd_ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7375):**

  ```lm2
  number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
  ```

  **C implementation:** [context.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-128)

  Source: [mpdecimal.h.in:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-274) · [LMX adapter: number.lm2:7367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7367) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c4ca99e5dfe1c8ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L9823)

  **Call shape [`mpd_invroot`](../../docs/core_catalog/bindings/number.lm2#L9823):**

  ```lm2
  number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-961)

  Source: [mpdecimal.h.in:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-649) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-961)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e22525231df81cfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L9832)

  **Call shape [`mpd_ln`](../../docs/core_catalog/bindings/number.lm2#L9832):**

  ```lm2
  number\decimal\mpdecimal\ln(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-708)

  Source: [mpdecimal.h.in:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-620) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-708)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9852f93ef4ffacc6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L9841)

  **Call shape [`mpd_log10`](../../docs/core_catalog/bindings/number.lm2#L9841):**

  ```lm2
  number\decimal\mpdecimal\log10(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-716)

  Source: [mpdecimal.h.in:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-621) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0592de724d7cafab).

  **Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L9850)

  **Call shape [`mpd_logb`](../../docs/core_catalog/bindings/number.lm2#L9850):**

  ```lm2
  number\decimal\mpdecimal\logb(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-382)

  Source: [mpdecimal.h.in:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-588) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6056ebc35b53b4b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L9689)

  **Call shape [`mpd_pow`](../../docs/core_catalog/bindings/number.lm2#L9689):**

  ```lm2
  number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
  ```

  **C implementation:** [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-856)

  Source: [mpdecimal.h.in:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-636) · [LMX adapter: number.lm2:9677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9677) · [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-856)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0ef0772c3b4bcb54).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L8729)

  exp(a)

  **Call shape [`mpd_qexp`](../../docs/core_catalog/bindings/number.lm2#L8729):**

  ```lm2
  number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4494)

  Source: [mpdecimal.c:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4492) · [mpdecimal.h.in:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-515) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_aef3fb57ade467d9).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8764)

  **Call shape [`mpd_qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8764):**

  ```lm2
  number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7996)

  Source: [mpdecimal.h.in:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-520) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9bd682fa5402afbe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L8776)

  ln(a)

  **Call shape [`mpd_qln`](../../docs/core_catalog/bindings/number.lm2#L8776):**

  ```lm2
  number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5059)

  Source: [mpdecimal.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5057) · [mpdecimal.h.in:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-517) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fabd6609c690af90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L7919)

  Set 'result' to log(10). Ulp error: abs(result - log(10)) < ulp(log(10)) Relative error: abs(result - log(10)) < 5 * 10**-prec * log(10)

  **Call shape [`mpd_qln10`](../../docs/core_catalog/bindings/number.lm2#L7919):**

  ```lm2
  number\decimal\mpdecimal\qln10(input_result input_prec input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The relative error is not derived from the ulp error, but
  calculated separately using the fact that 23/10 < log(10) < 24/10.

  </details>

  **C implementation:** [mpdecimal.c:4753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4753)

  Source: [mpdecimal.c:4744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4744) · [mpdecimal.h.in:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-516) · [LMX adapter: number.lm2:7907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7907)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_37a30720fef15926).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L8788)

  log10(a)

  **Call shape [`mpd_qlog10`](../../docs/core_catalog/bindings/number.lm2#L8788):**

  ```lm2
  number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5251)

  Source: [mpdecimal.c:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5249) · [mpdecimal.h.in:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-518) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8a17312f63bd317b).

  **Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L8800)

  Exponent of the magnitude of the most significant digit of the operand.

  **Call shape [`mpd_qlogb`](../../docs/core_catalog/bindings/number.lm2#L8800):**

  ```lm2
  number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2850)

  Source: [mpdecimal.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2848) · [mpdecimal.h.in:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-447) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a5f5f85a75b8edd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L9307)

  The power function: base**exp

  **Call shape [`mpd_qpow`](../../docs/core_catalog/bindings/number.lm2#L9307):**

  ```lm2
  number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6851)

  Source: [mpdecimal.c:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6849) · [mpdecimal.h.in:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-513) · [LMX adapter: number.lm2:9291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_79193ceb05a901f3).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8894)

  **Call shape [`mpd_qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8894):**

  ```lm2
  number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8168)

  Source: [mpdecimal.h.in:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-519) · [LMX adapter: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8691) · [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f86e399e7488426c).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L9924)

  **Call shape [`mpd_sqrt`](../../docs/core_catalog/bindings/number.lm2#L9924):**

  ```lm2
  number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-953)

  Source: [mpdecimal.h.in:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-648) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-953)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d37617e3865b5ae4).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp`, `base`, `mod` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context sets precision, rounding and exponent range. |
| `status` | Destination for completion flags of quiet `mpd_q*` forms. |

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4836)

  **Call shape [`decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4836):**

  ```lm2
  number\decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

  Source: [decDouble.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-103) · [LMX adapter: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a934efc247633d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5349)

  **Call shape [`decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5349):**

  ```lm2
  number\decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_15cb34d884e11f88"></a>
  **LMX example · `decNumberReduce`**

  Save the address returned by `decNumberReduce` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberReduce(inputDecNumber1 inputDecNumber2 inputDecContext3)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2307)

  Source: [decNumber.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-136) · [LMX adapter: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15cb34d884e11f88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5795)

  **Call shape [`decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5795):**

  ```lm2
  number\decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

  Source: [decQuad.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-125) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_78bfe599f8e24bd5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L9391)

  **Call shape [`mpd_powmod`](../../docs/core_catalog/bindings/number.lm2#L9391):**

  ```lm2
  number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
  ```

  **C implementation:** [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-864)

  Source: [mpdecimal.h.in:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-637) · [LMX adapter: number.lm2:9376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9376) · [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cec3100ecd97d96f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9353)

  The powmod function: (base**exp) % mod

  **Call shape [`mpd_qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9353):**

  ```lm2
  number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6972)

  Source: [mpdecimal.c:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6970) · [mpdecimal.h.in:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-514) · [LMX adapter: number.lm2:9334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_af078543fe38acf7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L9895)

  **Call shape [`mpd_reduce`](../../docs/core_catalog/bindings/number.lm2#L9895):**

  ```lm2
  number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-889)

  Source: [mpdecimal.h.in:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-640) · [LMX adapter: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9730) · [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-889)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c6e3b286c77684b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

[All operator groups](../operators.en.md)
