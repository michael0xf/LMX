# Decimal arithmetic

Decimal arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

A decimal value stores a coefficient and a power of ten. Its context specifies precision, rounding and error status. Fixed decimal32/64/128 formats and values with configurable precision use distinct operation families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L5005) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L8901) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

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

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L5702)
- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L5757)
- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L5777)
- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L5787)
- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L5797)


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

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L5807)
- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5872)
- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5902)
- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5912)
- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5922)
- [`number\decimal\and`](../../docs/core_catalog/bindings/number.lm2#L11058)
- [`number\decimal\or`](../../docs/core_catalog/bindings/number.lm2#L11113)
- [`number\decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L10058)
- [`number\decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L9921)
- [`number\decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L10103)
- [`number\decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L10113)
- [`number\decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L10123)
- [`number\decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L9696)
- [`number\decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L9784)
- [`number\decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L9701)
- [`number\decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L9212)
- [`number\decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L10133)
- [`number\decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L11123)
- [`number\decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L11133)
- [`number\decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L9672)
- [`number\decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L9677)
- [`number\decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L9682)
- [`number\decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L11143)


<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5932)
- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5987)
- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L6007)
- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L6017)
- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L6027)


<a id="purpose-rounding"></a>
## Rounding and precision


<a id="family-decimal64-2"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L6341)
- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5519)
- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5524)
- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L5752)
- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L5762)
- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L5782)
- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L6566)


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

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5579)
- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5584)
- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5867)
- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5589)
- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5882)
- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5897)
- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5907)
- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6210)
- [`number\decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L11160)
- [`number\decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L11165)
- [`number\decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L11303)
- [`number\decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L11195)
- [`number\decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L11230)
- [`number\decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L11235)
- [`number\decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L11108)
- [`number\decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L9906)
- [`number\decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L9831)
- [`number\decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L9916)
- [`number\decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L9951)
- [`number\decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L9956)
- [`number\decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L10098)
- [`number\decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L10108)
- [`number\decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L9966)
- [`number\decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L9765)
- [`number\decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L9770)
- [`number\decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L10118)
- [`number\decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L9986)
- [`number\decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L11118)
- [`number\decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L9659)
- [`number\decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L11128)
- [`number\decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L11265)


<a id="family-decimal128-2"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L6386)
- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5639)
- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5644)
- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5982)
- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5992)
- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L6012)
- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L6536)


<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1`, `arg2` — In `decimal32Canonical`, `arg1` is the destination number and `arg2` the source number.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L6551)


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

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L5509)
- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5549)
- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5559)
- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5564)
- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5569)
- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5877)
- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5604)
- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5629)
- [`number\decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L10702)
- [`number\decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L11190)
- [`number\decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L11339)
- [`number\decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L9119)
- [`number\decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L11205)
- [`number\decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L11210)
- [`number\decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L11215)
- [`number\decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L11220)
- [`number\decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L11278)
- [`number\decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L9911)
- [`number\decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L9926)
- [`number\decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L9931)
- [`number\decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L9287)
- [`number\decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L9936)
- [`number\decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L9941)
- [`number\decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L10147)
- [`number\decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L9981)
- [`number\decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L11260)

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

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L5534)
- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5599)
- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5654)
- [`number\decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L11292)
- [`number\decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L10193)
- [`number\decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L11245)

[All operator groups](../operators.en.md)
