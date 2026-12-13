# Arithmetic

Arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Arithmetic uses the selected precision and rounding mode. Division, integer division and remainder produce different results; FMA combines multiplication and addition with one final rounding.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3673) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6981) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-arithmetic"></a>
## Arithmetic


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4803)

  Computational (result is a decDouble)

  **Call shape [`decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4803):**

  ```lm2
  number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

  Source: [decDouble.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-82) · [LMX adapter: number.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4793) · [decDouble.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-83) · [LMX adapter: number.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4793)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_884790423f84e797).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4624)

  **Call shape [`decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4624):**

  ```lm2
  number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  Source: [decDouble.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-84) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36a4f31cea9c97bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

  <a id="scenario-more_science_decimal_invoice"></a>
  **An exact sum of decimal prices**

  Add prices 0.10 and 0.20 in the decDouble decimal format. The context supplies precision and rounding rules.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_decnumber.lm2"

  DecimalInvoice:
      return: int
      run:
          number\decimal\decnumber\decContext: ctx
          number\decimal\decnumber\decDouble: a b total
          [25]char: text
          number\decimal\decContextDefault(@ctx DecNumberNative\decimal64Context())
          number\decimal\decDoubleFromString(@a "0.10" @ctx)
          number\decimal\decDoubleFromString(@b "0.20" @ctx)
          number\decimal\decDoubleAdd(@total @a @b @ctx)
          number\decimal\decDoubleToString(@total @text[0])
          Standard\assert(Standard\strcmp(@text[0] "0.30") = 0)
          Standard\assert(ctx\status = 0)
          Standard\puts("decimal total = 0.30")
          return: 0
  ```

  The result is the string 0.30, without binary representation error for tenths; the context flags confirm an exact calculation.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.lm3&lang=en&ref=main#line-1)

- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4657)

  **Call shape [`decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4657):**

  ```lm2
  number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

  Source: [decDouble.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-86) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f4ddd7d78ce7947).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4665)

  **Call shape [`decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4665):**

  ```lm2
  number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

  Source: [decDouble.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-87) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5db588c0dbc6f3d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4608)

  **Call shape [`decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4608):**

  ```lm2
  number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

  Source: [decDouble.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-88) · [LMX adapter: number.lm2:4597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4597) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12b474623e05e9f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4810)

  **Call shape [`decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4810):**

  ```lm2
  number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

  Source: [decDouble.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-89) · [LMX adapter: number.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4793) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_89b6ac35ada267f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4705)

  **Call shape [`decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4705):**

  ```lm2
  number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

  Source: [decDouble.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-96) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a4ee95e031186d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4845)

  **Call shape [`decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4845):**

  ```lm2
  number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

  Source: [decDouble.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-101) · [LMX adapter: number.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4793) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_738b98cc0c1c4be7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4737)

  **Call shape [`decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4737):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

  Source: [decDouble.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-104) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_378253727df59869).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4745)

  **Call shape [`decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4745):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

  Source: [decDouble.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-105) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e086ad74fbd2ba29).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4780)

  **Call shape [`decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4780):**

  ```lm2
  number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

  Source: [decDouble.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-109) · [LMX adapter: number.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4613) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f2a555bf957fcad1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6486)

  **Call shape [`decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6486):**

  ```lm2
  number\decimal\decnumber\decDoubleZero(input_arg1)
  ```

  <a id="worked-capi_c75196c69b78055a"></a>
  **LMX example · `decDoubleZero`**

  Save the address returned by `decDoubleZero` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleZero(inputDecDouble1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decDouble.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-80) · [LMX adapter: number.lm2:6481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6481) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c75196c69b78055a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `c`, `result`, `q`, `r` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5276)

  Operators and elementary functions

  **Call shape [`decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5276):**

  ```lm2
  number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-727)

  Source: [decNumber.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-109) · [LMX adapter: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5266) · [decNumber.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-110) · [LMX adapter: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e79e3cdf0f5aa609).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L5038)

  This just calls the routine shared with Subtract

  **Call shape [`decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L5038):**

  ```lm2
  number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-759)

  Source: [decNumber.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-758) · [decNumber.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-111) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2e1fc3233e6498ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5088)

  **Call shape [`decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5088):**

  ```lm2
  number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-980)

  Source: [decNumber.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-117) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f48797d23663d75).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5097)

  **Call shape [`decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5097):**

  ```lm2
  number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1003)

  Source: [decNumber.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-118) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_52429a8c0d43bf1f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L5022)

  **Call shape [`decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L5022):**

  ```lm2
  number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decNumber.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1092)

  Source: [decNumber.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-120) · [LMX adapter: number.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5010) · [decNumber.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a640bd3db377046c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5290)

  **Call shape [`decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5290):**

  ```lm2
  number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1183)

  Source: [decNumber.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-121) · [LMX adapter: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5266) · [decNumber.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6326a713faa602d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5141)

  **Call shape [`decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5141):**

  ```lm2
  number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1900)

  Source: [decNumber.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-130) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a8588dcde5585a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5352)

  **Call shape [`decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5352):**

  ```lm2
  number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1870)

  Source: [decNumber.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-133) · [LMX adapter: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5266) · [decNumber.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9f7849a6b5e5aafa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5191)

  **Call shape [`decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5191):**

  ```lm2
  number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2391)

  Source: [decNumber.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-137) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:2384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a84f88b7919600b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5200)

  **Call shape [`decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5200):**

  ```lm2
  number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2414)

  Source: [decNumber.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-138) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e94fca15ee372726).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5253)

  **Call shape [`decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5253):**

  ```lm2
  number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3143)

  Source: [decNumber.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-145) · [LMX adapter: number.lm2:5027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5027) · [decNumber.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_174a33509817b343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6502)

  Memset is not used as it is much slower in some environments.

  **Call shape [`decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6502):**

  ```lm2
  number\decimal\decnumber\decNumberZero(input_arg1)
  ```

  <a id="worked-capi_77e9bdf974669374"></a>
  **LMX example · `decNumberZero`**

  Save the address returned by `decNumberZero` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberZero(inputDecNumber1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decNumber.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3586)

  Source: [decNumber.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3585) · [decNumber.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-162) · [LMX adapter: number.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6491)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_77e9bdf974669374).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L9760)

  **Call shape [`mpd_abs`](../../docs/core_catalog/bindings/number.lm2#L9760):**

  ```lm2
  number\decimal\mpdecimal\abs(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

  Source: [mpdecimal.h.in:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-597) · [LMX adapter: number.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_54c0703bc5f4dc8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7261)

  **Call shape [`mpd_abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7261):**

  ```lm2
  number\decimal\mpdecimal\abs_uint(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

  Source: [mpdecimal.h.in:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-574) · [LMX adapter: number.lm2:7251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7251) · [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d83777c31763d2b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L9530)

  **Call shape [`mpd_add`](../../docs/core_catalog/bindings/number.lm2#L9530):**

  ```lm2
  number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-495)

  Source: [mpdecimal.h.in:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-601) · [LMX adapter: number.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d87a24f4dd762bd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L8165)

  **Call shape [`mpd_add_i32`](../../docs/core_catalog/bindings/number.lm2#L8165):**

  ```lm2
  number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

  Source: [mpdecimal.h.in:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-603) · [LMX adapter: number.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68ad8e1a4e9c673c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L8280)

  **Call shape [`mpd_add_i64`](../../docs/core_catalog/bindings/number.lm2#L8280):**

  ```lm2
  number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

  Source: [mpdecimal.h.in:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-651) · [LMX adapter: number.lm2:8267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff35a1f3c059c417).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8454)

  **Call shape [`mpd_add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8454):**

  ```lm2
  number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

  Source: [mpdecimal.h.in:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-602) · [LMX adapter: number.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5ab9787ad4aaa6f6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L10071)

  **Call shape [`mpd_add_u32`](../../docs/core_catalog/bindings/number.lm2#L10071):**

  ```lm2
  number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

  Source: [mpdecimal.h.in:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-605) · [LMX adapter: number.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_934ac655faad512b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L10186)

  **Call shape [`mpd_add_u64`](../../docs/core_catalog/bindings/number.lm2#L10186):**

  ```lm2
  number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

  Source: [mpdecimal.h.in:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-652) · [LMX adapter: number.lm2:10173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d6030886b3dd0a2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L8674)

  **Call shape [`mpd_add_uint`](../../docs/core_catalog/bindings/number.lm2#L8674):**

  ```lm2
  number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

  Source: [mpdecimal.h.in:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-604) · [LMX adapter: number.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_47dc88f2ac17b13d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7527)

  **Call shape [`mpd_addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7527):**

  ```lm2
  number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
  ```

  **C implementation:** [context.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-278)

  Source: [mpdecimal.h.in:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-293) · [LMX adapter: number.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7519) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_05f50e34b898f9de).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10964)

  1 if dec is positive, -1 if dec is negative

  **Call shape [`mpd_arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10964):**

  ```lm2
  number\decimal\mpdecimal\arith_sign(input_dec)
  ```

  **C implementation:** [mpdecimal.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-391)

  Source: [mpdecimal.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-389) · [mpdecimal.h.in:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-717) · [LMX adapter: number.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2be2cd5f09d47060).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L9436)

  **Call shape [`mpd_div`](../../docs/core_catalog/bindings/number.lm2#L9436):**

  ```lm2
  number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-615)

  Source: [mpdecimal.h.in:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-611) · [LMX adapter: number.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422) · [mpsignal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_60e1bbab199aaa2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L8176)

  **Call shape [`mpd_div_i32`](../../docs/core_catalog/bindings/number.lm2#L8176):**

  ```lm2
  number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

  Source: [mpdecimal.h.in:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-613) · [LMX adapter: number.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4087326395df3b88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L8291)

  **Call shape [`mpd_div_i64`](../../docs/core_catalog/bindings/number.lm2#L8291):**

  ```lm2
  number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

  Source: [mpdecimal.h.in:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-655) · [LMX adapter: number.lm2:8267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_450753ba58feee93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8465)

  **Call shape [`mpd_div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8465):**

  ```lm2
  number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

  Source: [mpdecimal.h.in:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-612) · [LMX adapter: number.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_34bd045475ff1594).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L10082)

  **Call shape [`mpd_div_u32`](../../docs/core_catalog/bindings/number.lm2#L10082):**

  ```lm2
  number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

  Source: [mpdecimal.h.in:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-615) · [LMX adapter: number.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b7f6baae61fd6c0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L10197)

  **Call shape [`mpd_div_u64`](../../docs/core_catalog/bindings/number.lm2#L10197):**

  ```lm2
  number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

  Source: [mpdecimal.h.in:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-656) · [LMX adapter: number.lm2:10173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b42ee3d1a7292eef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L8685)

  **Call shape [`mpd_div_uint`](../../docs/core_catalog/bindings/number.lm2#L8685):**

  ```lm2
  number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

  Source: [mpdecimal.h.in:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-614) · [LMX adapter: number.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1ef91d7a09b0ec73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L9446)

  **Call shape [`mpd_divint`](../../docs/core_catalog/bindings/number.lm2#L9446):**

  ```lm2
  number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

  Source: [mpdecimal.h.in:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-617) · [LMX adapter: number.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422) · [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb54c979b38dde56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L10293)

  **Call shape [`mpd_divmod`](../../docs/core_catalog/bindings/number.lm2#L10293):**

  ```lm2
  number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

  Source: [mpdecimal.h.in:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-616) · [LMX adapter: number.lm2:10282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10282) · [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d7be5b6faaabec8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L9400)

  **Call shape [`mpd_fma`](../../docs/core_catalog/bindings/number.lm2#L9400):**

  ```lm2
  number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
  ```

  **C implementation:** [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

  Source: [mpdecimal.h.in:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-619) · [LMX adapter: number.lm2:9388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9388) · [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_01bc734b808fcb23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L9834)

  **Call shape [`mpd_invert`](../../docs/core_catalog/bindings/number.lm2#L9834):**

  ```lm2
  number\decimal\mpdecimal\invert(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

  Source: [mpdecimal.h.in:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-587) · [LMX adapter: number.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac06d3393d94ae30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L9604)

  **Call shape [`mpd_mul`](../../docs/core_catalog/bindings/number.lm2#L9604):**

  ```lm2
  number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-764)

  Source: [mpdecimal.h.in:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-627) · [LMX adapter: number.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-763)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_658171793694bd94).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8187)

  **Call shape [`mpd_mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8187):**

  ```lm2
  number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

  Source: [mpdecimal.h.in:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-629) · [LMX adapter: number.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7d4fbb46411386b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8302)

  **Call shape [`mpd_mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8302):**

  ```lm2
  number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

  Source: [mpdecimal.h.in:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-657) · [LMX adapter: number.lm2:8267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6dfc76af2e264aa9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8476)

  **Call shape [`mpd_mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8476):**

  ```lm2
  number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

  Source: [mpdecimal.h.in:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-628) · [LMX adapter: number.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7163c5353185566f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L10093)

  **Call shape [`mpd_mul_u32`](../../docs/core_catalog/bindings/number.lm2#L10093):**

  ```lm2
  number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

  Source: [mpdecimal.h.in:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-631) · [LMX adapter: number.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b7c6b1492f30dbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10208)

  **Call shape [`mpd_mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10208):**

  ```lm2
  number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

  Source: [mpdecimal.h.in:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-658) · [LMX adapter: number.lm2:10173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93dce99ed77f0eba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8696)

  **Call shape [`mpd_mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8696):**

  ```lm2
  number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

  Source: [mpdecimal.h.in:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-630) · [LMX adapter: number.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8fddc64a4c26fa30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L9906)

  **Call shape [`mpd_plus`](../../docs/core_catalog/bindings/number.lm2#L9906):**

  ```lm2
  number\decimal\mpdecimal\plus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

  Source: [mpdecimal.h.in:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-635) · [LMX adapter: number.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3cf0f91b99ff1b71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L8747)

  The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

  **Call shape [`mpd_qabs`](../../docs/core_catalog/bindings/number.lm2#L8747):**

  ```lm2
  number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3291)

  Source: [mpdecimal.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3285) · [mpdecimal.h.in:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-474) · [LMX adapter: number.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b99290af41e6056e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7352)

  Same as above, but gets the absolute value, i.e. the sign is ignored.

  **Call shape [`mpd_qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7352):**

  ```lm2
  number\decimal\mpdecimal\qabs_uint(input_dec input_status)
  ```

  **C implementation:** [mpdecimal.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1405)

  Source: [mpdecimal.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1403) · [mpdecimal.h.in:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-422) · [LMX adapter: number.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71229a12ce10b866).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L9123)

  Add a and b.

  **Call shape [`mpd_qadd`](../../docs/core_catalog/bindings/number.lm2#L9123):**

  ```lm2
  number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3493)

  Source: [mpdecimal.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3491) · [mpdecimal.h.in:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-488) · [LMX adapter: number.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b79dfc9443157755).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L8106)

  Add decimal and int32_t.

  **Call shape [`mpd_qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L8106):**

  ```lm2
  number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3611)

  Source: [mpdecimal.c:3609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3609) · [mpdecimal.h.in:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-490) · [LMX adapter: number.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_606e3e1110cf4caa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8220)

  Add decimal and int64_t.

  **Call shape [`mpd_qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8220):**

  ```lm2
  number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3628) · [mpdecimal.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3644)

  Source: [mpdecimal.c:3626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3626) · [mpdecimal.h.in:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-522) · [LMX adapter: number.lm2:8203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_883b11bcdea005c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8335)

  Add decimal and mpd_ssize_t.

  **Call shape [`mpd_qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8335):**

  ```lm2
  number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3555)

  Source: [mpdecimal.c:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3553) · [mpdecimal.h.in:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-489) · [LMX adapter: number.lm2:8318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e0f96347066959b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L10012)

  Add decimal and uint32_t.

  **Call shape [`mpd_qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L10012):**

  ```lm2
  number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3619)

  Source: [mpdecimal.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3617) · [mpdecimal.h.in:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-492) · [LMX adapter: number.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ddd8e28f7c76f34b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10126)

  Add decimal and uint64_t.

  **Call shape [`mpd_qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10126):**

  ```lm2
  number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3636) · [mpdecimal.c:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3658)

  Source: [mpdecimal.c:3634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3634) · [mpdecimal.h.in:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-523) · [LMX adapter: number.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3ca6baf373ac8d93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8614)

  Add decimal and mpd_uint_t.

  **Call shape [`mpd_qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8614):**

  ```lm2
  number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3569)

  Source: [mpdecimal.c:3567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3567) · [mpdecimal.h.in:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-491) · [LMX adapter: number.lm2:8597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b0dfb4fa5a0cb834).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L9022)

  Divide a by b.

  **Call shape [`mpd_qdiv`](../../docs/core_catalog/bindings/number.lm2#L9022):**

  ```lm2
  number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3877)

  Source: [mpdecimal.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3875) · [mpdecimal.h.in:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-504) · [LMX adapter: number.lm2:9004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_675e1a28f6926ab4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8120)

  Divide decimal by int32_t.

  **Call shape [`mpd_qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8120):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4219)

  Source: [mpdecimal.c:4217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4217) · [mpdecimal.h.in:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-506) · [LMX adapter: number.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff9f4e346eb8a039).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8234)

  Divide decimal by int64_t.

  **Call shape [`mpd_qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8234):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:4236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4236) · [mpdecimal.c:4252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4252)

  Source: [mpdecimal.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4234) · [mpdecimal.h.in:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-528) · [LMX adapter: number.lm2:8203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ca1392721b2366b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8349)

  Divide decimal by mpd_ssize_t.

  **Call shape [`mpd_qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8349):**

  ```lm2
  number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4191)

  Source: [mpdecimal.c:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4189) · [mpdecimal.h.in:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-505) · [LMX adapter: number.lm2:8318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_016297d8bbf3779c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L10026)

  Divide decimal by uint32_t.

  **Call shape [`mpd_qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L10026):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4227)

  Source: [mpdecimal.c:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4225) · [mpdecimal.h.in:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-508) · [LMX adapter: number.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db968b725c18c373).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10140)

  Divide decimal by uint64_t.

  **Call shape [`mpd_qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10140):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4244) · [mpdecimal.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4266)

  Source: [mpdecimal.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4242) · [mpdecimal.h.in:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-529) · [LMX adapter: number.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb3d7b071d5a085).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8628)

  Divide decimal by mpd_uint_t.

  **Call shape [`mpd_qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8628):**

  ```lm2
  number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4205)

  Source: [mpdecimal.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4203) · [mpdecimal.h.in:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-507) · [LMX adapter: number.lm2:8597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3cb76cb8e47cd87).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L9034)

  **Call shape [`mpd_qdivint`](../../docs/core_catalog/bindings/number.lm2#L9034):**

  ```lm2
  number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

  Source: [mpdecimal.h.in:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-509) · [LMX adapter: number.lm2:9004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004) · [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6bf299916a8ad17c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10277)

  Integer division with remainder.

  **Call shape [`mpd_qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10277):**

  ```lm2
  number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4094)

  Source: [mpdecimal.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4092) · [mpdecimal.h.in:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-512) · [LMX adapter: number.lm2:10262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_340202c4d1e70c89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L9362)

  Fused multiply-add: (a * b) + c, with a single final rounding.

  **Call shape [`mpd_qfma`](../../docs/core_catalog/bindings/number.lm2#L9362):**

  ```lm2
  number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4635)

  Source: [mpdecimal.c:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4633) · [mpdecimal.h.in:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-503) · [LMX adapter: number.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ec520e2df1f1eab2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L9207)

  Multiply a and b.

  **Call shape [`mpd_qmul`](../../docs/core_catalog/bindings/number.lm2#L9207):**

  ```lm2
  number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6135)

  Source: [mpdecimal.c:6133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6133) · [mpdecimal.h.in:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-498) · [LMX adapter: number.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d863b5fe7cab85b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8133)

  **Call shape [`mpd_qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8133):**

  ```lm2
  number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

  Source: [mpdecimal.h.in:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-500) · [LMX adapter: number.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089) · [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_19d79e50d213d26b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8248)

  Multiply decimal and int64_t.

  **Call shape [`mpd_qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8248):**

  ```lm2
  number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:6200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6200) · [mpdecimal.c:6215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6215)

  Source: [mpdecimal.c:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6213) · [mpdecimal.h.in:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-526) · [LMX adapter: number.lm2:8203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac9baed4b96110e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8363)

  Multiply decimal and mpd_ssize_t.

  **Call shape [`mpd_qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8363):**

  ```lm2
  number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6158)

  Source: [mpdecimal.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6156) · [mpdecimal.h.in:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-499) · [LMX adapter: number.lm2:8318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e29d02cfcb3c6b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L10039)

  **Call shape [`mpd_qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L10039):**

  ```lm2
  number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

  Source: [mpdecimal.h.in:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-502) · [LMX adapter: number.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995) · [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f919e037927ea8c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10154)

  Multiply decimal and uint64_t.

  **Call shape [`mpd_qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10154):**

  ```lm2
  number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:6207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6207) · [mpdecimal.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6229)

  Source: [mpdecimal.c:6227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6227) · [mpdecimal.h.in:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-527) · [LMX adapter: number.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_49006c534c2dcd4a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8642)

  Multiply decimal and mpd_uint_t.

  **Call shape [`mpd_qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8642):**

  ```lm2
  number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6172)

  Source: [mpdecimal.c:6170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6170) · [mpdecimal.h.in:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-501) · [LMX adapter: number.lm2:8597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_75a1678993e9aeb6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L8889)

  Like the plus operator.

  **Call shape [`mpd_qplus`](../../docs/core_catalog/bindings/number.lm2#L8889):**

  ```lm2
  number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6265)

  Source: [mpdecimal.c:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6263) · [mpdecimal.h.in:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-480) · [LMX adapter: number.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6466e823e524dba1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L9052)

  **Call shape [`mpd_qrem`](../../docs/core_catalog/bindings/number.lm2#L9052):**

  ```lm2
  number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

  Source: [mpdecimal.h.in:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-510) · [LMX adapter: number.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038) · [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1673691791886939).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L9064)

  **Call shape [`mpd_qrem_near`](../../docs/core_catalog/bindings/number.lm2#L9064):**

  ```lm2
  number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

  Source: [mpdecimal.h.in:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-511) · [LMX adapter: number.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038) · [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_df72f2e9d547c6ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L9307)

  Subtract b from a.

  **Call shape [`mpd_qsub`](../../docs/core_catalog/bindings/number.lm2#L9307):**

  ```lm2
  number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3524)

  Source: [mpdecimal.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3522) · [mpdecimal.h.in:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-493) · [LMX adapter: number.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5fc2e21609a0d300).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8147)

  Subtract int32_t from decimal.

  **Call shape [`mpd_qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8147):**

  ```lm2
  number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3673)

  Source: [mpdecimal.c:3671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3671) · [mpdecimal.h.in:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-495) · [LMX adapter: number.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_424ad2423d51f09d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8262)

  Subtract int64_t from decimal.

  **Call shape [`mpd_qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8262):**

  ```lm2
  number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3690) · [mpdecimal.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3706)

  Source: [mpdecimal.c:3688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3688) · [mpdecimal.h.in:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-524) · [LMX adapter: number.lm2:8203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bf4435d33ecb474c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8377)

  Subtract mpd_ssize_t from decimal.

  **Call shape [`mpd_qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8377):**

  ```lm2
  number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3583)

  Source: [mpdecimal.c:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3581) · [mpdecimal.h.in:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-494) · [LMX adapter: number.lm2:8318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0c89616659ab257a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L10053)

  Subtract uint32_t from decimal.

  **Call shape [`mpd_qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L10053):**

  ```lm2
  number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3681)

  Source: [mpdecimal.c:3679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3679) · [mpdecimal.h.in:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-497) · [LMX adapter: number.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_373a884711400340).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10168)

  Subtract uint64_t from decimal.

  **Call shape [`mpd_qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10168):**

  ```lm2
  number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3698) · [mpdecimal.c:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3720)

  Source: [mpdecimal.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3696) · [mpdecimal.h.in:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-525) · [LMX adapter: number.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4dc04436fb9438c7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8656)

  Subtract mpd_uint_t from decimal.

  **Call shape [`mpd_qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8656):**

  ```lm2
  number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3597)

  Source: [mpdecimal.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3595) · [mpdecimal.h.in:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-496) · [LMX adapter: number.lm2:8597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b5f3e8fdb2876bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L9461)

  **Call shape [`mpd_rem`](../../docs/core_catalog/bindings/number.lm2#L9461):**

  ```lm2
  number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

  Source: [mpdecimal.h.in:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-641) · [LMX adapter: number.lm2:9450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450) · [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_930566aece8b5697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L9471)

  **Call shape [`mpd_rem_near`](../../docs/core_catalog/bindings/number.lm2#L9471):**

  ```lm2
  number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

  Source: [mpdecimal.h.in:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-642) · [LMX adapter: number.lm2:9450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450) · [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3dfa222a01b0454).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L9683)

  **Call shape [`mpd_sub`](../../docs/core_catalog/bindings/number.lm2#L9683):**

  ```lm2
  number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-503)

  Source: [mpdecimal.h.in:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-606) · [LMX adapter: number.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17e994e2adea7842).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8198)

  **Call shape [`mpd_sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8198):**

  ```lm2
  number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

  Source: [mpdecimal.h.in:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-608) · [LMX adapter: number.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6c7b4439dea41840).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8313)

  **Call shape [`mpd_sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8313):**

  ```lm2
  number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

  Source: [mpdecimal.h.in:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-653) · [LMX adapter: number.lm2:8267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf648ea1e37d78bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8487)

  **Call shape [`mpd_sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8487):**

  ```lm2
  number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

  Source: [mpdecimal.h.in:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-607) · [LMX adapter: number.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_48eeae7501a0b7f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L10104)

  **Call shape [`mpd_sub_u32`](../../docs/core_catalog/bindings/number.lm2#L10104):**

  ```lm2
  number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

  Source: [mpdecimal.h.in:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-610) · [LMX adapter: number.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f208c54809865e57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10219)

  **Call shape [`mpd_sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10219):**

  ```lm2
  number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

  Source: [mpdecimal.h.in:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-654) · [LMX adapter: number.lm2:10173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_11a7b35a18b2263b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8707)

  **Call shape [`mpd_sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8707):**

  ```lm2
  number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

  Source: [mpdecimal.h.in:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-609) · [LMX adapter: number.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7aedc756f877e822).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10491)

  Fill destination with zeros

  **Call shape [`mpd_uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10491):**

  ```lm2
  number\decimal\mpdecimal\uint_zero(input_dest input_len)
  ```

  **C implementation:** [mpdecimal.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-452)

  Source: [mpdecimal.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-450) · [mpdecimal.h.in:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-790) · [LMX adapter: number.lm2:10484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d88161a96035c632).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11341)

  set coefficient to zero or all nines

  **Call shape [`mpd_zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11341):**

  ```lm2
  number\decimal\mpdecimal\zerocoeff(input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set coefficient to zero

  </details>

  **C implementation:** [mpdecimal.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-776)

  Source: [mpdecimal.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-774) · [mpdecimal.h.in:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-397) · [LMX adapter: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_535f4954735a01ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5754)

  Computational (result is a decQuad)

  **Call shape [`decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5754):**

  ```lm2
  number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

  Source: [decQuad.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-104) · [LMX adapter: number.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5744) · [decQuad.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-105) · [LMX adapter: number.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5262ae8b8c671a1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5575)

  **Call shape [`decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5575):**

  ```lm2
  number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  Source: [decQuad.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-106) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_379eb11a7e629a62).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5608)

  **Call shape [`decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5608):**

  ```lm2
  number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

  Source: [decQuad.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-108) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_16bd22f7721edda2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5616)

  **Call shape [`decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5616):**

  ```lm2
  number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

  Source: [decQuad.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-109) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dd0e1c78b59106cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5559)

  **Call shape [`decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5559):**

  ```lm2
  number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

  Source: [decQuad.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-110) · [LMX adapter: number.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5548) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c15c8f260089248b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5761)

  **Call shape [`decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5761):**

  ```lm2
  number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

  Source: [decQuad.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-111) · [LMX adapter: number.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5744) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a57cd15b133a59f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5656)

  **Call shape [`decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5656):**

  ```lm2
  number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

  Source: [decQuad.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-118) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ff474e1d2976eccc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5796)

  **Call shape [`decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5796):**

  ```lm2
  number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

  Source: [decQuad.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-123) · [LMX adapter: number.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5744) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_11128a84c094657f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5688)

  **Call shape [`decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5688):**

  ```lm2
  number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

  Source: [decQuad.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-126) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_41aed78c9356a4bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5696)

  **Call shape [`decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5696):**

  ```lm2
  number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

  Source: [decQuad.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-127) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_38902307f5ef3adf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5731)

  **Call shape [`decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5731):**

  ```lm2
  number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

  Source: [decQuad.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-131) · [LMX adapter: number.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5564) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8ce9940bce1ae040).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6512)

  **Call shape [`decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6512):**

  ```lm2
  number\decimal\decnumber\decQuadZero(input_arg1)
  ```

  <a id="worked-capi_eff61ca56b0e4818"></a>
  **LMX example · `decQuadZero`**

  Save the address returned by `decQuadZero` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadZero(inputDecQuad1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decQuad.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-102) · [LMX adapter: number.lm2:6507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6507) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_eff61ca56b0e4818).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — Mutable `decSingle` number into which `decSingleZero` writes zero.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6522)

  **Call shape [`decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6522):**

  ```lm2
  number\decimal\decnumber\decSingleZero(input_arg1)
  ```

  <a id="worked-capi_db5a651b988da88e"></a>
  **LMX example · `decSingleZero`**

  Save the address returned by `decSingleZero` and check it before accessing the data.

  ```lm2
  @number\decimal\decnumber\decSingle: address := number\decimal\decnumber\decSingleZero(inputDecSingle1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decSingle.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-72) · [LMX adapter: number.lm2:6517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6517) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_db5a651b988da88e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
