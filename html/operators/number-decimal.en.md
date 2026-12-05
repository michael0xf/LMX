# Decimal arithmetic

Decimal arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md)

Group: `number\decimal`.

A decimal value stores a coefficient and a power of ten. Its context specifies precision, rounding and error status. Fixed decimal32/64/128 formats and values with configurable precision use distinct operation families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_decnumber.lm3) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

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

- `number\decimal\decDoubleAnd`
- `number\decimal\decDoubleOr`
- `number\decimal\decDoubleRotate`
- `number\decimal\decDoubleShift`
- `number\decimal\decDoubleXor`


<a id="family-precision"></a>
### Configurable precision

- `number\decimal\decNumberAnd`
- `number\decimal\decNumberOr`
- `number\decimal\decNumberRotate`
- `number\decimal\decNumberShift`
- `number\decimal\decNumberXor`
- `number\decimal\mpd_and`
- `number\decimal\mpd_or`
- `number\decimal\mpd_qand`
- `number\decimal\mpd_qinvert`
- `number\decimal\mpd_qor`
- `number\decimal\mpd_qrotate`
- `number\decimal\mpd_qshift`
- `number\decimal\mpd_qshiftl`
- `number\decimal\mpd_qshiftn`
- `number\decimal\mpd_qshiftr`
- `number\decimal\mpd_qshiftr_inplace`
- `number\decimal\mpd_qxor`
- `number\decimal\mpd_rotate`
- `number\decimal\mpd_shift`
- `number\decimal\mpd_shiftl`
- `number\decimal\mpd_shiftn`
- `number\decimal\mpd_shiftr`
- `number\decimal\mpd_xor`


<a id="family-decimal128"></a>
### decimal128 format

- `number\decimal\decQuadAnd`
- `number\decimal\decQuadOr`
- `number\decimal\decQuadRotate`
- `number\decimal\decQuadShift`
- `number\decimal\decQuadXor`


<a id="purpose-rounding"></a>
## Rounding and precision


<a id="family-decimal64-2"></a>
### decimal64 format

- `number\decimal\decDoubleCanonical`
- `number\decimal\decDoubleNextMinus`
- `number\decimal\decDoubleNextPlus`
- `number\decimal\decDoubleNextToward`
- `number\decimal\decDoubleQuantize`
- `number\decimal\decDoubleScaleB`
- `number\decimal\decimal64Canonical`


<a id="family-precision-2"></a>
### Configurable precision

- `number\decimal\decNumberNextMinus`
- `number\decimal\decNumberNextPlus`
- `number\decimal\decNumberNextToward`
- `number\decimal\decNumberNormalize`
- `number\decimal\decNumberQuantize`
- `number\decimal\decNumberRescale`
- `number\decimal\decNumberScaleB`
- `number\decimal\decNumberTrim`
- `number\decimal\mpd_canonical`
- `number\decimal\mpd_ceil`
- `number\decimal\mpd_finalize`
- `number\decimal\mpd_floor`
- `number\decimal\mpd_next_minus`
- `number\decimal\mpd_next_plus`
- `number\decimal\mpd_next_toward`
- `number\decimal\mpd_qceil`
- `number\decimal\mpd_qfinalize`
- `number\decimal\mpd_qfloor`
- `number\decimal\mpd_qnext_minus`
- `number\decimal\mpd_qnext_plus`
- `number\decimal\mpd_qnext_toward`
- `number\decimal\mpd_qquantize`
- `number\decimal\mpd_qreduce`
- `number\decimal\mpd_qrescale`
- `number\decimal\mpd_qrescale_fmt`
- `number\decimal\mpd_qscaleb`
- `number\decimal\mpd_qtrunc`
- `number\decimal\mpd_quantize`
- `number\decimal\mpd_rescale`
- `number\decimal\mpd_scaleb`
- `number\decimal\mpd_trunc`


<a id="family-decimal128-2"></a>
### decimal128 format

- `number\decimal\decQuadCanonical`
- `number\decimal\decQuadNextMinus`
- `number\decimal\decQuadNextPlus`
- `number\decimal\decQuadNextToward`
- `number\decimal\decQuadQuantize`
- `number\decimal\decQuadScaleB`
- `number\decimal\decimal128Canonical`


<a id="family-decimal32"></a>
### decimal32 format

- `number\decimal\decimal32Canonical`


<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- `number\decimal\decDoubleLogB`
- `number\decimal\decNumberExp`
- `number\decimal\decNumberLn`
- `number\decimal\decNumberLog10`
- `number\decimal\decNumberLogB`
- `number\decimal\decNumberPower`
- `number\decimal\decNumberSquareRoot`
- `number\decimal\decQuadLogB`
- `number\decimal\mpd_adjexp`
- `number\decimal\mpd_exp`
- `number\decimal\mpd_exp_digits`
- `number\decimal\mpd_ieee_context`
- `number\decimal\mpd_invroot`
- `number\decimal\mpd_ln`
- `number\decimal\mpd_log10`
- `number\decimal\mpd_logb`
- `number\decimal\mpd_pow`
- `number\decimal\mpd_qexp`
- `number\decimal\mpd_qinvroot`
- `number\decimal\mpd_qln`
- `number\decimal\mpd_qln10`
- `number\decimal\mpd_qlog10`
- `number\decimal\mpd_qlogb`
- `number\decimal\mpd_qpow`
- `number\decimal\mpd_qsqrt`
- `number\decimal\mpd_sqrt`

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

- `number\decimal\decDoubleReduce`
- `number\decimal\decNumberReduce`
- `number\decimal\decQuadReduce`
- `number\decimal\mpd_powmod`
- `number\decimal\mpd_qpowmod`
- `number\decimal\mpd_reduce`

[All operator groups](../operators.en.md)
