# Arithmetic

Arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number.decimal`.

Arithmetic uses the selected precision and rounding mode. Division, integer division and remainder produce different results; FMA combines multiplication and addition with one final rounding.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_decnumber.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3612) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mpdecimal.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6860) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-arithmetic"></a>
## Arithmetic


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number.decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4621)

  Computational (result is a decDouble)

  **Call shape [`decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4621):**

  ```lm2
  number.decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

  Source: [decDouble.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-82) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611) · [decDouble.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-83) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_884790423f84e797).

  <a id="reading-method-capi_884790423f84e797"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4442)

  **Call shape [`decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4442):**

  ```lm2
  number.decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  Source: [decDouble.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-84) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_36a4f31cea9c97bd).

  <a id="reading-method-capi_36a4f31cea9c97bd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

  <a id="scenario-more_science_decimal_invoice"></a>
  **An exact sum of decimal prices**

  Add prices 0.10 and 0.20 in the decDouble decimal format. The context supplies precision and rounding rules.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_decnumber.lm2"

  DecimalInvoice:
      return: int
      run:
          ctx :number.decimal\decnumber\decContext
          number.decimal\decnumber\decDouble: a b total
          text :[25]char
          number.decimal\decContextDefault(@ctx base_decnumber.decimal64Context())
          number.decimal\decDoubleFromString(@a "0.10" @ctx)
          number.decimal\decDoubleFromString(@b "0.20" @ctx)
          number.decimal\decDoubleAdd(@total @a @b @ctx)
          number.decimal\decDoubleToString(@total @text[0])
          standard.assert(standard.strcmp(@text[0] "0.30") = 0)
          standard.assert(ctx\status = 0)
          standard.puts("decimal total = 0.30")
          return: 0
  ```

  The result is the string 0.30, without binary representation error for tenths; the context flags confirm an exact calculation.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.lm3&lang=en&ref=main#line-1)

- [`number.decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4475)

  **Call shape [`decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4475):**

  ```lm2
  number.decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

  Source: [decDouble.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-86) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f4ddd7d78ce7947).

  <a id="reading-method-capi_0f4ddd7d78ce7947"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4483)

  **Call shape [`decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4483):**

  ```lm2
  number.decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

  Source: [decDouble.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-87) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5db588c0dbc6f3d9).

  <a id="reading-method-capi_5db588c0dbc6f3d9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4426)

  **Call shape [`decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4426):**

  ```lm2
  number.decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

  Source: [decDouble.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-88) · [LMX adapter: number.lm2:4415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4415) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_12b474623e05e9f9).

  <a id="reading-method-capi_12b474623e05e9f9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4628)

  **Call shape [`decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4628):**

  ```lm2
  number.decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

  Source: [decDouble.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-89) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_89b6ac35ada267f0).

  <a id="reading-method-capi_89b6ac35ada267f0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4523)

  **Call shape [`decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4523):**

  ```lm2
  number.decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

  Source: [decDouble.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-96) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6a4ee95e031186d8).

  <a id="reading-method-capi_6a4ee95e031186d8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4663)

  **Call shape [`decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4663):**

  ```lm2
  number.decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

  Source: [decDouble.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-101) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4611) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_738b98cc0c1c4be7).

  <a id="reading-method-capi_738b98cc0c1c4be7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4555)

  **Call shape [`decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4555):**

  ```lm2
  number.decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

  Source: [decDouble.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-104) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_378253727df59869).

  <a id="reading-method-capi_378253727df59869"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4563)

  **Call shape [`decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4563):**

  ```lm2
  number.decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

  Source: [decDouble.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-105) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e086ad74fbd2ba29).

  <a id="reading-method-capi_e086ad74fbd2ba29"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4598)

  **Call shape [`decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4598):**

  ```lm2
  number.decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

  Source: [decDouble.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-109) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4431) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f2a555bf957fcad1).

  <a id="reading-method-capi_f2a555bf957fcad1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6304)

  **Call shape [`decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6304):**

  ```lm2
  number.decimal\decnumber\decDoubleZero(input_arg1)
  ```

  <a id="worked-capi_c75196c69b78055a"></a>
  **LMX example · `decDoubleZero`**

  Save the address returned by `decDoubleZero` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decDouble number.decimal\decnumber\decDoubleZero(inputDecDouble1)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decDouble.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-80) · [LMX adapter: number.lm2:6299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6299) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c75196c69b78055a).

  <a id="reading-method-capi_c75196c69b78055a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `c`, `result`, `q`, `r` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number.decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5094)

  Operators and elementary functions

  **Call shape [`decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5094):**

  ```lm2
  number.decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-727)

  Source: [decNumber.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-109) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-110) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e79e3cdf0f5aa609).

  <a id="reading-method-capi_e79e3cdf0f5aa609"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L4856)

  This just calls the routine shared with Subtract

  **Call shape [`decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L4856):**

  ```lm2
  number.decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-759)

  Source: [decNumber.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-758) · [decNumber.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-111) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2e1fc3233e6498ba).

  <a id="reading-method-capi_2e1fc3233e6498ba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L4906)

  **Call shape [`decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L4906):**

  ```lm2
  number.decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-980)

  Source: [decNumber.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-117) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_0f48797d23663d75).

  <a id="reading-method-capi_0f48797d23663d75"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4915)

  **Call shape [`decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4915):**

  ```lm2
  number.decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1003)

  Source: [decNumber.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-118) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_52429a8c0d43bf1f).

  <a id="reading-method-capi_52429a8c0d43bf1f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L4840)

  **Call shape [`decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L4840):**

  ```lm2
  number.decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decNumber.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1092)

  Source: [decNumber.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-120) · [LMX adapter: number.lm2:4828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4828) · [decNumber.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a640bd3db377046c).

  <a id="reading-method-capi_a640bd3db377046c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5108)

  **Call shape [`decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5108):**

  ```lm2
  number.decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1183)

  Source: [decNumber.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-121) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6326a713faa602d5).

  <a id="reading-method-capi_6326a713faa602d5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L4959)

  **Call shape [`decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L4959):**

  ```lm2
  number.decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1900)

  Source: [decNumber.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-130) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a8588dcde5585a0).

  <a id="reading-method-capi_3a8588dcde5585a0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5170)

  **Call shape [`decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5170):**

  ```lm2
  number.decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decNumber.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1870)

  Source: [decNumber.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-133) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5084) · [decNumber.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9f7849a6b5e5aafa).

  <a id="reading-method-capi_9f7849a6b5e5aafa"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5009)

  **Call shape [`decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5009):**

  ```lm2
  number.decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2391)

  Source: [decNumber.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-137) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:2384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3a84f88b7919600b).

  <a id="reading-method-capi_3a84f88b7919600b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5018)

  **Call shape [`decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5018):**

  ```lm2
  number.decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2414)

  Source: [decNumber.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-138) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_e94fca15ee372726).

  <a id="reading-method-capi_e94fca15ee372726"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5071)

  **Call shape [`decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5071):**

  ```lm2
  number.decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decNumber.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3143)

  Source: [decNumber.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-145) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4845) · [decNumber.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_174a33509817b343).

  <a id="reading-method-capi_174a33509817b343"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6320)

  Memset is not used as it is much slower in some environments.

  **Call shape [`decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6320):**

  ```lm2
  number.decimal\decnumber\decNumberZero(input_arg1)
  ```

  <a id="worked-capi_77e9bdf974669374"></a>
  **LMX example · `decNumberZero`**

  Save the address returned by `decNumberZero` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decNumberZero(inputDecNumber1)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decNumber.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3586)

  Source: [decNumber.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3585) · [decNumber.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-162) · [LMX adapter: number.lm2:6309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_77e9bdf974669374).

  <a id="reading-method-capi_77e9bdf974669374"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L9640)

  **Call shape [`mpd_abs`](../../docs/core_catalog/bindings/number.lm2#L9640):**

  ```lm2
  number.decimal\mpdecimal\abs(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

  Source: [mpdecimal.h.in:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-597) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_54c0703bc5f4dc8d).

  <a id="reading-method-capi_54c0703bc5f4dc8d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7141)

  **Call shape [`mpd_abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7141):**

  ```lm2
  number.decimal\mpdecimal\abs_uint(input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

  Source: [mpdecimal.h.in:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-574) · [LMX adapter: number.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7131) · [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d83777c31763d2b4).

  <a id="reading-method-capi_d83777c31763d2b4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add`](../../docs/core_catalog/bindings/number.lm2#L9410)

  **Call shape [`mpd_add`](../../docs/core_catalog/bindings/number.lm2#L9410):**

  ```lm2
  number.decimal\mpdecimal\add(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-495)

  Source: [mpdecimal.h.in:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-601) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d87a24f4dd762bd7).

  <a id="reading-method-capi_d87a24f4dd762bd7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L8045)

  **Call shape [`mpd_add_i32`](../../docs/core_catalog/bindings/number.lm2#L8045):**

  ```lm2
  number.decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

  Source: [mpdecimal.h.in:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-603) · [LMX adapter: number.lm2:8032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8032) · [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_68ad8e1a4e9c673c).

  <a id="reading-method-capi_68ad8e1a4e9c673c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L8160)

  **Call shape [`mpd_add_i64`](../../docs/core_catalog/bindings/number.lm2#L8160):**

  ```lm2
  number.decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

  Source: [mpdecimal.h.in:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-651) · [LMX adapter: number.lm2:8147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8147) · [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff35a1f3c059c417).

  <a id="reading-method-capi_ff35a1f3c059c417"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8334)

  **Call shape [`mpd_add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8334):**

  ```lm2
  number.decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

  Source: [mpdecimal.h.in:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-602) · [LMX adapter: number.lm2:8321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8321) · [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5ab9787ad4aaa6f6).

  <a id="reading-method-capi_5ab9787ad4aaa6f6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L9951)

  **Call shape [`mpd_add_u32`](../../docs/core_catalog/bindings/number.lm2#L9951):**

  ```lm2
  number.decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

  Source: [mpdecimal.h.in:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-605) · [LMX adapter: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9938) · [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_934ac655faad512b).

  <a id="reading-method-capi_934ac655faad512b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L10066)

  **Call shape [`mpd_add_u64`](../../docs/core_catalog/bindings/number.lm2#L10066):**

  ```lm2
  number.decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

  Source: [mpdecimal.h.in:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-652) · [LMX adapter: number.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10053) · [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d6030886b3dd0a2d).

  <a id="reading-method-capi_d6030886b3dd0a2d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L8554)

  **Call shape [`mpd_add_uint`](../../docs/core_catalog/bindings/number.lm2#L8554):**

  ```lm2
  number.decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

  Source: [mpdecimal.h.in:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-604) · [LMX adapter: number.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8541) · [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_47dc88f2ac17b13d).

  <a id="reading-method-capi_47dc88f2ac17b13d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7407)

  **Call shape [`mpd_addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7407):**

  ```lm2
  number.decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
  ```

  **C implementation:** [context.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-278)

  Source: [mpdecimal.h.in:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-293) · [LMX adapter: number.lm2:7399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7399) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_05f50e34b898f9de).

  <a id="reading-method-capi_05f50e34b898f9de"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10760)

  1 if dec is positive, -1 if dec is negative

  **Call shape [`mpd_arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10760):**

  ```lm2
  number.decimal\mpdecimal\arith_sign(input_dec)
  ```

  **C implementation:** [mpdecimal.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-391)

  Source: [mpdecimal.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-389) · [mpdecimal.h.in:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-717) · [LMX adapter: number.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2be2cd5f09d47060).

  <a id="reading-method-capi_2be2cd5f09d47060"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div`](../../docs/core_catalog/bindings/number.lm2#L9316)

  **Call shape [`mpd_div`](../../docs/core_catalog/bindings/number.lm2#L9316):**

  ```lm2
  number.decimal\mpdecimal\div(input_q input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-615)

  Source: [mpdecimal.h.in:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-611) · [LMX adapter: number.lm2:9302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9302) · [mpsignal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_60e1bbab199aaa2e).

  <a id="reading-method-capi_60e1bbab199aaa2e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L8056)

  **Call shape [`mpd_div_i32`](../../docs/core_catalog/bindings/number.lm2#L8056):**

  ```lm2
  number.decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

  Source: [mpdecimal.h.in:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-613) · [LMX adapter: number.lm2:8032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8032) · [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4087326395df3b88).

  <a id="reading-method-capi_4087326395df3b88"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L8171)

  **Call shape [`mpd_div_i64`](../../docs/core_catalog/bindings/number.lm2#L8171):**

  ```lm2
  number.decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

  Source: [mpdecimal.h.in:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-655) · [LMX adapter: number.lm2:8147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8147) · [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_450753ba58feee93).

  <a id="reading-method-capi_450753ba58feee93"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8345)

  **Call shape [`mpd_div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8345):**

  ```lm2
  number.decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

  Source: [mpdecimal.h.in:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-612) · [LMX adapter: number.lm2:8321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8321) · [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_34bd045475ff1594).

  <a id="reading-method-capi_34bd045475ff1594"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L9962)

  **Call shape [`mpd_div_u32`](../../docs/core_catalog/bindings/number.lm2#L9962):**

  ```lm2
  number.decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

  Source: [mpdecimal.h.in:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-615) · [LMX adapter: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9938) · [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b7f6baae61fd6c0d).

  <a id="reading-method-capi_b7f6baae61fd6c0d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L10077)

  **Call shape [`mpd_div_u64`](../../docs/core_catalog/bindings/number.lm2#L10077):**

  ```lm2
  number.decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

  Source: [mpdecimal.h.in:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-656) · [LMX adapter: number.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10053) · [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b42ee3d1a7292eef).

  <a id="reading-method-capi_b42ee3d1a7292eef"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L8565)

  **Call shape [`mpd_div_uint`](../../docs/core_catalog/bindings/number.lm2#L8565):**

  ```lm2
  number.decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

  Source: [mpdecimal.h.in:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-614) · [LMX adapter: number.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8541) · [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1ef91d7a09b0ec73).

  <a id="reading-method-capi_1ef91d7a09b0ec73"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L9326)

  **Call shape [`mpd_divint`](../../docs/core_catalog/bindings/number.lm2#L9326):**

  ```lm2
  number.decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

  Source: [mpdecimal.h.in:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-617) · [LMX adapter: number.lm2:9302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9302) · [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bb54c979b38dde56).

  <a id="reading-method-capi_bb54c979b38dde56"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L10173)

  **Call shape [`mpd_divmod`](../../docs/core_catalog/bindings/number.lm2#L10173):**

  ```lm2
  number.decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

  Source: [mpdecimal.h.in:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-616) · [LMX adapter: number.lm2:10162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10162) · [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d7be5b6faaabec8e).

  <a id="reading-method-capi_d7be5b6faaabec8e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L9280)

  **Call shape [`mpd_fma`](../../docs/core_catalog/bindings/number.lm2#L9280):**

  ```lm2
  number.decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
  ```

  **C implementation:** [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

  Source: [mpdecimal.h.in:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-619) · [LMX adapter: number.lm2:9268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9268) · [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_01bc734b808fcb23).

  <a id="reading-method-capi_01bc734b808fcb23"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L9714)

  **Call shape [`mpd_invert`](../../docs/core_catalog/bindings/number.lm2#L9714):**

  ```lm2
  number.decimal\mpdecimal\invert(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

  Source: [mpdecimal.h.in:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-587) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac06d3393d94ae30).

  <a id="reading-method-capi_ac06d3393d94ae30"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L9484)

  **Call shape [`mpd_mul`](../../docs/core_catalog/bindings/number.lm2#L9484):**

  ```lm2
  number.decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-764)

  Source: [mpdecimal.h.in:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-627) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-763)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_658171793694bd94).

  <a id="reading-method-capi_658171793694bd94"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8067)

  **Call shape [`mpd_mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8067):**

  ```lm2
  number.decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

  Source: [mpdecimal.h.in:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-629) · [LMX adapter: number.lm2:8032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8032) · [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7d4fbb46411386b2).

  <a id="reading-method-capi_7d4fbb46411386b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8182)

  **Call shape [`mpd_mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8182):**

  ```lm2
  number.decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

  Source: [mpdecimal.h.in:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-657) · [LMX adapter: number.lm2:8147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8147) · [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6dfc76af2e264aa9).

  <a id="reading-method-capi_6dfc76af2e264aa9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8356)

  **Call shape [`mpd_mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8356):**

  ```lm2
  number.decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

  Source: [mpdecimal.h.in:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-628) · [LMX adapter: number.lm2:8321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8321) · [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7163c5353185566f).

  <a id="reading-method-capi_7163c5353185566f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L9973)

  **Call shape [`mpd_mul_u32`](../../docs/core_catalog/bindings/number.lm2#L9973):**

  ```lm2
  number.decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

  Source: [mpdecimal.h.in:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-631) · [LMX adapter: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9938) · [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b7c6b1492f30dbf).

  <a id="reading-method-capi_1b7c6b1492f30dbf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10088)

  **Call shape [`mpd_mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10088):**

  ```lm2
  number.decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

  Source: [mpdecimal.h.in:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-658) · [LMX adapter: number.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10053) · [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_93dce99ed77f0eba).

  <a id="reading-method-capi_93dce99ed77f0eba"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8576)

  **Call shape [`mpd_mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8576):**

  ```lm2
  number.decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

  Source: [mpdecimal.h.in:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-630) · [LMX adapter: number.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8541) · [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8fddc64a4c26fa30).

  <a id="reading-method-capi_8fddc64a4c26fa30"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L9786)

  **Call shape [`mpd_plus`](../../docs/core_catalog/bindings/number.lm2#L9786):**

  ```lm2
  number.decimal\mpdecimal\plus(input_result input_a input_ctx)
  ```

  **C implementation:** [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

  Source: [mpdecimal.h.in:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-635) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9630) · [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3cf0f91b99ff1b71).

  <a id="reading-method-capi_3cf0f91b99ff1b71"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L8627)

  The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

  **Call shape [`mpd_qabs`](../../docs/core_catalog/bindings/number.lm2#L8627):**

  ```lm2
  number.decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3291)

  Source: [mpdecimal.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3285) · [mpdecimal.h.in:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-474) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8612)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b99290af41e6056e).

  <a id="reading-method-capi_b99290af41e6056e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7232)

  Same as above, but gets the absolute value, i.e. the sign is ignored.

  **Call shape [`mpd_qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7232):**

  ```lm2
  number.decimal\mpdecimal\qabs_uint(input_dec input_status)
  ```

  **C implementation:** [mpdecimal.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1405)

  Source: [mpdecimal.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1403) · [mpdecimal.h.in:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-422) · [LMX adapter: number.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_71229a12ce10b866).

  <a id="reading-method-capi_71229a12ce10b866"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L9003)

  Add a and b.

  **Call shape [`mpd_qadd`](../../docs/core_catalog/bindings/number.lm2#L9003):**

  ```lm2
  number.decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3493)

  Source: [mpdecimal.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3491) · [mpdecimal.h.in:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-488) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b79dfc9443157755).

  <a id="reading-method-capi_b79dfc9443157755"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L7986)

  Add decimal and int32_t.

  **Call shape [`mpd_qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L7986):**

  ```lm2
  number.decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3611)

  Source: [mpdecimal.c:3609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3609) · [mpdecimal.h.in:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-490) · [LMX adapter: number.lm2:7969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_606e3e1110cf4caa).

  <a id="reading-method-capi_606e3e1110cf4caa"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8100)

  Add decimal and int64_t.

  **Call shape [`mpd_qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8100):**

  ```lm2
  number.decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3628) · [mpdecimal.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3644)

  Source: [mpdecimal.c:3626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3626) · [mpdecimal.h.in:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-522) · [LMX adapter: number.lm2:8083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_883b11bcdea005c4).

  <a id="reading-method-capi_883b11bcdea005c4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8215)

  Add decimal and mpd_ssize_t.

  **Call shape [`mpd_qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8215):**

  ```lm2
  number.decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3555)

  Source: [mpdecimal.c:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3553) · [mpdecimal.h.in:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-489) · [LMX adapter: number.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e0f96347066959b0).

  <a id="reading-method-capi_e0f96347066959b0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L9892)

  Add decimal and uint32_t.

  **Call shape [`mpd_qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L9892):**

  ```lm2
  number.decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3619)

  Source: [mpdecimal.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3617) · [mpdecimal.h.in:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-492) · [LMX adapter: number.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ddd8e28f7c76f34b).

  <a id="reading-method-capi_ddd8e28f7c76f34b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10006)

  Add decimal and uint64_t.

  **Call shape [`mpd_qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10006):**

  ```lm2
  number.decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3636) · [mpdecimal.c:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3658)

  Source: [mpdecimal.c:3634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3634) · [mpdecimal.h.in:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-523) · [LMX adapter: number.lm2:9989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3ca6baf373ac8d93).

  <a id="reading-method-capi_3ca6baf373ac8d93"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8494)

  Add decimal and mpd_uint_t.

  **Call shape [`mpd_qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8494):**

  ```lm2
  number.decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3569)

  Source: [mpdecimal.c:3567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3567) · [mpdecimal.h.in:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-491) · [LMX adapter: number.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b0dfb4fa5a0cb834).

  <a id="reading-method-capi_b0dfb4fa5a0cb834"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L8902)

  Divide a by b.

  **Call shape [`mpd_qdiv`](../../docs/core_catalog/bindings/number.lm2#L8902):**

  ```lm2
  number.decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3877)

  Source: [mpdecimal.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3875) · [mpdecimal.h.in:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-504) · [LMX adapter: number.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8884)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_675e1a28f6926ab4).

  <a id="reading-method-capi_675e1a28f6926ab4"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8000)

  Divide decimal by int32_t.

  **Call shape [`mpd_qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8000):**

  ```lm2
  number.decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4219)

  Source: [mpdecimal.c:4217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4217) · [mpdecimal.h.in:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-506) · [LMX adapter: number.lm2:7969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ff9f4e346eb8a039).

  <a id="reading-method-capi_ff9f4e346eb8a039"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8114)

  Divide decimal by int64_t.

  **Call shape [`mpd_qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8114):**

  ```lm2
  number.decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:4236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4236) · [mpdecimal.c:4252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4252)

  Source: [mpdecimal.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4234) · [mpdecimal.h.in:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-528) · [LMX adapter: number.lm2:8083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ca1392721b2366b2).

  <a id="reading-method-capi_ca1392721b2366b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8229)

  Divide decimal by mpd_ssize_t.

  **Call shape [`mpd_qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8229):**

  ```lm2
  number.decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4191)

  Source: [mpdecimal.c:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4189) · [mpdecimal.h.in:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-505) · [LMX adapter: number.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_016297d8bbf3779c).

  <a id="reading-method-capi_016297d8bbf3779c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L9906)

  Divide decimal by uint32_t.

  **Call shape [`mpd_qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L9906):**

  ```lm2
  number.decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4227)

  Source: [mpdecimal.c:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4225) · [mpdecimal.h.in:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-508) · [LMX adapter: number.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_db968b725c18c373).

  <a id="reading-method-capi_db968b725c18c373"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10020)

  Divide decimal by uint64_t.

  **Call shape [`mpd_qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10020):**

  ```lm2
  number.decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4244) · [mpdecimal.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4266)

  Source: [mpdecimal.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4242) · [mpdecimal.h.in:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-529) · [LMX adapter: number.lm2:9989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_efb3d7b071d5a085).

  <a id="reading-method-capi_efb3d7b071d5a085"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8508)

  Divide decimal by mpd_uint_t.

  **Call shape [`mpd_qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8508):**

  ```lm2
  number.decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4205)

  Source: [mpdecimal.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4203) · [mpdecimal.h.in:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-507) · [LMX adapter: number.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3cb76cb8e47cd87).

  <a id="reading-method-capi_e3cb76cb8e47cd87"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L8914)

  **Call shape [`mpd_qdivint`](../../docs/core_catalog/bindings/number.lm2#L8914):**

  ```lm2
  number.decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

  Source: [mpdecimal.h.in:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-509) · [LMX adapter: number.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8884) · [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6bf299916a8ad17c).

  <a id="reading-method-capi_6bf299916a8ad17c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10157)

  Integer division with remainder.

  **Call shape [`mpd_qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10157):**

  ```lm2
  number.decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4094)

  Source: [mpdecimal.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4092) · [mpdecimal.h.in:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-512) · [LMX adapter: number.lm2:10142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_340202c4d1e70c89).

  <a id="reading-method-capi_340202c4d1e70c89"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L9242)

  Fused multiply-add: (a * b) + c, with a single final rounding.

  **Call shape [`mpd_qfma`](../../docs/core_catalog/bindings/number.lm2#L9242):**

  ```lm2
  number.decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4635)

  Source: [mpdecimal.c:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4633) · [mpdecimal.h.in:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-503) · [LMX adapter: number.lm2:9226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9226)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ec520e2df1f1eab2).

  <a id="reading-method-capi_ec520e2df1f1eab2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L9087)

  Multiply a and b.

  **Call shape [`mpd_qmul`](../../docs/core_catalog/bindings/number.lm2#L9087):**

  ```lm2
  number.decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6135)

  Source: [mpdecimal.c:6133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6133) · [mpdecimal.h.in:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-498) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d863b5fe7cab85b2).

  <a id="reading-method-capi_d863b5fe7cab85b2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8013)

  **Call shape [`mpd_qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8013):**

  ```lm2
  number.decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

  Source: [mpdecimal.h.in:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-500) · [LMX adapter: number.lm2:7969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7969) · [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_19d79e50d213d26b).

  <a id="reading-method-capi_19d79e50d213d26b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8128)

  Multiply decimal and int64_t.

  **Call shape [`mpd_qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8128):**

  ```lm2
  number.decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:6200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6200) · [mpdecimal.c:6215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6215)

  Source: [mpdecimal.c:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6213) · [mpdecimal.h.in:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-526) · [LMX adapter: number.lm2:8083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ac9baed4b96110e0).

  <a id="reading-method-capi_ac9baed4b96110e0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8243)

  Multiply decimal and mpd_ssize_t.

  **Call shape [`mpd_qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8243):**

  ```lm2
  number.decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6158)

  Source: [mpdecimal.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6156) · [mpdecimal.h.in:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-499) · [LMX adapter: number.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5e29d02cfcb3c6b0).

  <a id="reading-method-capi_5e29d02cfcb3c6b0"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L9919)

  **Call shape [`mpd_qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L9919):**

  ```lm2
  number.decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

  Source: [mpdecimal.h.in:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-502) · [LMX adapter: number.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9875) · [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6f919e037927ea8c).

  <a id="reading-method-capi_6f919e037927ea8c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10034)

  Multiply decimal and uint64_t.

  **Call shape [`mpd_qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10034):**

  ```lm2
  number.decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:6207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6207) · [mpdecimal.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6229)

  Source: [mpdecimal.c:6227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6227) · [mpdecimal.h.in:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-527) · [LMX adapter: number.lm2:9989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_49006c534c2dcd4a).

  <a id="reading-method-capi_49006c534c2dcd4a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8522)

  Multiply decimal and mpd_uint_t.

  **Call shape [`mpd_qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8522):**

  ```lm2
  number.decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6172)

  Source: [mpdecimal.c:6170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6170) · [mpdecimal.h.in:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-501) · [LMX adapter: number.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_75a1678993e9aeb6).

  <a id="reading-method-capi_75a1678993e9aeb6"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L8769)

  Like the plus operator.

  **Call shape [`mpd_qplus`](../../docs/core_catalog/bindings/number.lm2#L8769):**

  ```lm2
  number.decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6265)

  Source: [mpdecimal.c:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6263) · [mpdecimal.h.in:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-480) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8612)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6466e823e524dba1).

  <a id="reading-method-capi_6466e823e524dba1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L8932)

  **Call shape [`mpd_qrem`](../../docs/core_catalog/bindings/number.lm2#L8932):**

  ```lm2
  number.decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

  Source: [mpdecimal.h.in:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-510) · [LMX adapter: number.lm2:8918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8918) · [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1673691791886939).

  <a id="reading-method-capi_1673691791886939"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L8944)

  **Call shape [`mpd_qrem_near`](../../docs/core_catalog/bindings/number.lm2#L8944):**

  ```lm2
  number.decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

  Source: [mpdecimal.h.in:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-511) · [LMX adapter: number.lm2:8918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8918) · [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_df72f2e9d547c6ed).

  <a id="reading-method-capi_df72f2e9d547c6ed"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L9187)

  Subtract b from a.

  **Call shape [`mpd_qsub`](../../docs/core_catalog/bindings/number.lm2#L9187):**

  ```lm2
  number.decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3524)

  Source: [mpdecimal.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3522) · [mpdecimal.h.in:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-493) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5fc2e21609a0d300).

  <a id="reading-method-capi_5fc2e21609a0d300"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8027)

  Subtract int32_t from decimal.

  **Call shape [`mpd_qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8027):**

  ```lm2
  number.decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3673)

  Source: [mpdecimal.c:3671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3671) · [mpdecimal.h.in:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-495) · [LMX adapter: number.lm2:7969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_424ad2423d51f09d).

  <a id="reading-method-capi_424ad2423d51f09d"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8142)

  Subtract int64_t from decimal.

  **Call shape [`mpd_qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8142):**

  ```lm2
  number.decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3690) · [mpdecimal.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3706)

  Source: [mpdecimal.c:3688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3688) · [mpdecimal.h.in:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-524) · [LMX adapter: number.lm2:8083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_bf4435d33ecb474c).

  <a id="reading-method-capi_bf4435d33ecb474c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8257)

  Subtract mpd_ssize_t from decimal.

  **Call shape [`mpd_qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8257):**

  ```lm2
  number.decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3583)

  Source: [mpdecimal.c:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3581) · [mpdecimal.h.in:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-494) · [LMX adapter: number.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0c89616659ab257a).

  <a id="reading-method-capi_0c89616659ab257a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L9933)

  Subtract uint32_t from decimal.

  **Call shape [`mpd_qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L9933):**

  ```lm2
  number.decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3681)

  Source: [mpdecimal.c:3679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3679) · [mpdecimal.h.in:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-497) · [LMX adapter: number.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_373a884711400340).

  <a id="reading-method-capi_373a884711400340"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10048)

  Subtract uint64_t from decimal.

  **Call shape [`mpd_qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10048):**

  ```lm2
  number.decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation — source variants:** [mpdecimal.c:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3698) · [mpdecimal.c:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3720)

  Source: [mpdecimal.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3696) · [mpdecimal.h.in:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-525) · [LMX adapter: number.lm2:9989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4dc04436fb9438c7).

  <a id="reading-method-capi_4dc04436fb9438c7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8536)

  Subtract mpd_uint_t from decimal.

  **Call shape [`mpd_qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8536):**

  ```lm2
  number.decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
  ```

  **C implementation:** [mpdecimal.c:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3597)

  Source: [mpdecimal.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3595) · [mpdecimal.h.in:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-496) · [LMX adapter: number.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1b5f3e8fdb2876bb).

  <a id="reading-method-capi_1b5f3e8fdb2876bb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L9341)

  **Call shape [`mpd_rem`](../../docs/core_catalog/bindings/number.lm2#L9341):**

  ```lm2
  number.decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

  Source: [mpdecimal.h.in:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-641) · [LMX adapter: number.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9330) · [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_930566aece8b5697).

  <a id="reading-method-capi_930566aece8b5697"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L9351)

  **Call shape [`mpd_rem_near`](../../docs/core_catalog/bindings/number.lm2#L9351):**

  ```lm2
  number.decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

  Source: [mpdecimal.h.in:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-642) · [LMX adapter: number.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9330) · [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3dfa222a01b0454).

  <a id="reading-method-capi_e3dfa222a01b0454"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L9563)

  **Call shape [`mpd_sub`](../../docs/core_catalog/bindings/number.lm2#L9563):**

  ```lm2
  number.decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-503)

  Source: [mpdecimal.h.in:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-606) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9397) · [mpsignal.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_17e994e2adea7842).

  <a id="reading-method-capi_17e994e2adea7842"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8078)

  **Call shape [`mpd_sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8078):**

  ```lm2
  number.decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

  Source: [mpdecimal.h.in:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-608) · [LMX adapter: number.lm2:8032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8032) · [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6c7b4439dea41840).

  <a id="reading-method-capi_6c7b4439dea41840"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8193)

  **Call shape [`mpd_sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8193):**

  ```lm2
  number.decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

  Source: [mpdecimal.h.in:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-653) · [LMX adapter: number.lm2:8147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8147) · [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf648ea1e37d78bf).

  <a id="reading-method-capi_cf648ea1e37d78bf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8367)

  **Call shape [`mpd_sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8367):**

  ```lm2
  number.decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

  Source: [mpdecimal.h.in:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-607) · [LMX adapter: number.lm2:8321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8321) · [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_48eeae7501a0b7f7).

  <a id="reading-method-capi_48eeae7501a0b7f7"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L9984)

  **Call shape [`mpd_sub_u32`](../../docs/core_catalog/bindings/number.lm2#L9984):**

  ```lm2
  number.decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

  Source: [mpdecimal.h.in:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-610) · [LMX adapter: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9938) · [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f208c54809865e57).

  <a id="reading-method-capi_f208c54809865e57"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10099)

  **Call shape [`mpd_sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10099):**

  ```lm2
  number.decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

  Source: [mpdecimal.h.in:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-654) · [LMX adapter: number.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10053) · [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_11a7b35a18b2263b).

  <a id="reading-method-capi_11a7b35a18b2263b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8587)

  **Call shape [`mpd_sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8587):**

  ```lm2
  number.decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
  ```

  **C implementation:** [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

  Source: [mpdecimal.h.in:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-609) · [LMX adapter: number.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8541) · [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_7aedc756f877e822).

  <a id="reading-method-capi_7aedc756f877e822"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10371)

  Fill destination with zeros

  **Call shape [`mpd_uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10371):**

  ```lm2
  number.decimal\mpdecimal\uint_zero(input_dest input_len)
  ```

  **C implementation:** [mpdecimal.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-452)

  Source: [mpdecimal.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-450) · [mpdecimal.h.in:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-790) · [LMX adapter: number.lm2:10364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d88161a96035c632).

  <a id="reading-method-capi_d88161a96035c632"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11137)

  set coefficient to zero or all nines

  **Call shape [`mpd_zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11137):**

  ```lm2
  number.decimal\mpdecimal\zerocoeff(input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set coefficient to zero

  </details>

  **C implementation:** [mpdecimal.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-776)

  Source: [mpdecimal.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-774) · [mpdecimal.h.in:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-397) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_535f4954735a01ca).

  <a id="reading-method-capi_535f4954735a01ca"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4`, `arg5` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number.decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5572)

  Computational (result is a decQuad)

  **Call shape [`decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5572):**

  ```lm2
  number.decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

  Source: [decQuad.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-104) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562) · [decQuad.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-105) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5262ae8b8c671a1c).

  <a id="reading-method-capi_5262ae8b8c671a1c"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5393)

  **Call shape [`decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5393):**

  ```lm2
  number.decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  Source: [decQuad.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-106) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_379eb11a7e629a62).

  <a id="reading-method-capi_379eb11a7e629a62"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5426)

  **Call shape [`decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5426):**

  ```lm2
  number.decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

  Source: [decQuad.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-108) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_16bd22f7721edda2).

  <a id="reading-method-capi_16bd22f7721edda2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5434)

  **Call shape [`decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5434):**

  ```lm2
  number.decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

  Source: [decQuad.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-109) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_dd0e1c78b59106cb).

  <a id="reading-method-capi_dd0e1c78b59106cb"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5377)

  **Call shape [`decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5377):**

  ```lm2
  number.decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

  Source: [decQuad.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-110) · [LMX adapter: number.lm2:5366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5366) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c15c8f260089248b).

  <a id="reading-method-capi_c15c8f260089248b"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5579)

  **Call shape [`decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5579):**

  ```lm2
  number.decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

  Source: [decQuad.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-111) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a57cd15b133a59f5).

  <a id="reading-method-capi_a57cd15b133a59f5"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5474)

  **Call shape [`decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5474):**

  ```lm2
  number.decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

  Source: [decQuad.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-118) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ff474e1d2976eccc).

  <a id="reading-method-capi_ff474e1d2976eccc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5614)

  **Call shape [`decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5614):**

  ```lm2
  number.decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

  Source: [decQuad.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-123) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5562) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_11128a84c094657f).

  <a id="reading-method-capi_11128a84c094657f"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5506)

  **Call shape [`decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5506):**

  ```lm2
  number.decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

  Source: [decQuad.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-126) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_41aed78c9356a4bf).

  <a id="reading-method-capi_41aed78c9356a4bf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5514)

  **Call shape [`decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5514):**

  ```lm2
  number.decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

  Source: [decQuad.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-127) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_38902307f5ef3adf).

  <a id="reading-method-capi_38902307f5ef3adf"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5549)

  **Call shape [`decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5549):**

  ```lm2
  number.decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

  Source: [decQuad.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-131) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5382) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_8ce9940bce1ae040).

  <a id="reading-method-capi_8ce9940bce1ae040"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`number.decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6330)

  **Call shape [`decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6330):**

  ```lm2
  number.decimal\decnumber\decQuadZero(input_arg1)
  ```

  <a id="worked-capi_eff61ca56b0e4818"></a>
  **LMX example · `decQuadZero`**

  Save the address returned by `decQuadZero` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decQuad number.decimal\decnumber\decQuadZero(inputDecQuad1)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decQuad.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-102) · [LMX adapter: number.lm2:6325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6325) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_eff61ca56b0e4818).

  <a id="reading-method-capi_eff61ca56b0e4818"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — Mutable `decSingle` number into which `decSingleZero` writes zero.

- [`number.decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6340)

  **Call shape [`decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6340):**

  ```lm2
  number.decimal\decnumber\decSingleZero(input_arg1)
  ```

  <a id="worked-capi_db5a651b988da88e"></a>
  **LMX example · `decSingleZero`**

  Save the address returned by `decSingleZero` and check it before accessing the data.

  ```lm2
  address :@number.decimal\decnumber\decSingle number.decimal\decnumber\decSingleZero(inputDecSingle1)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

  Source: [decSingle.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-72) · [LMX adapter: number.lm2:6335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6335) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_db5a651b988da88e).

  <a id="reading-method-capi_db5a651b988da88e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
