# Decimal arithmetic

Decimal arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2762)
- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3433)
- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3533)
- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3604)
- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3810)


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

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3866)
- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4360)
- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4478)
- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4536)
- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4683)
- [`number\decimal\mpd_and`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3221)
- [`number\decimal\mpd_or`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4841)
- [`number\decimal\mpd_qand`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5067)
- [`number\decimal\mpd_qinvert`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5627)
- [`number\decimal\mpd_qor`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6002)
- [`number\decimal\mpd_qrotate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6189)
- [`number\decimal\mpd_qshift`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6502)
- [`number\decimal\mpd_qshiftl`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6518)
- [`number\decimal\mpd_qshiftn`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6533)
- [`number\decimal\mpd_qshiftr`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6549)
- [`number\decimal\mpd_qshiftr_inplace`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6564)
- [`number\decimal\mpd_qxor`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6824)
- [`number\decimal\mpd_rotate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6953)
- [`number\decimal\mpd_shift`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7346)
- [`number\decimal\mpd_shiftl`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7361)
- [`number\decimal\mpd_shiftn`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7376)
- [`number\decimal\mpd_shiftr`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7391)
- [`number\decimal\mpd_xor`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7789)


<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4769)
- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5426)
- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5526)
- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5597)
- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5790)


<a id="purpose-rounding"></a>
## Rounding and precision


<a id="family-decimal64-2"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2777)
- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3390)
- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3404)
- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3418)
- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3462)
- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3561)
- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6253)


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

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4303)
- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4317)
- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4331)
- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4346)
- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4404)
- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4463)
- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4507)
- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4660)
- [`number\decimal\mpd_canonical`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3298)
- [`number\decimal\mpd_ceil`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3312)
- [`number\decimal\mpd_finalize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3814)
- [`number\decimal\mpd_floor`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3827)
- [`number\decimal\mpd_next_minus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4798)
- [`number\decimal\mpd_next_plus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4812)
- [`number\decimal\mpd_next_toward`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4826)
- [`number\decimal\mpd_qceil`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5083)
- [`number\decimal\mpd_qfinalize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5437)
- [`number\decimal\mpd_qfloor`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5451)
- [`number\decimal\mpd_qnext_minus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5956)
- [`number\decimal\mpd_qnext_plus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5971)
- [`number\decimal\mpd_qnext_toward`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5986)
- [`number\decimal\mpd_qquantize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6066)
- [`number\decimal\mpd_qreduce`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6082)
- [`number\decimal\mpd_qrescale`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6129)
- [`number\decimal\mpd_qrescale_fmt`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6145)
- [`number\decimal\mpd_qscaleb`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6235)
- [`number\decimal\mpd_qtrunc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6794)
- [`number\decimal\mpd_quantize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6809)
- [`number\decimal\mpd_rescale`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6910)
- [`number\decimal\mpd_scaleb`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7009)
- [`number\decimal\mpd_trunc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7727)


<a id="family-decimal128-2"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4784)
- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5383)
- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5397)
- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5411)
- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5455)
- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5554)
- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6069)


<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1`, `arg2` — In `decimal32Canonical`, `arg1` is the destination number and `arg2` the source number.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6161)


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

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3287)
- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4049)
- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4172)
- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4186)
- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4200)
- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4389)
- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4551)
- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5280)
- [`number\decimal\mpd_adjexp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3196)
- [`number\decimal\mpd_exp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3756)
- [`number\decimal\mpd_exp_digits`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3770)
- [`number\decimal\mpd_ieee_context`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4072)
- [`number\decimal\mpd_invroot`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4146)
- [`number\decimal\mpd_ln`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4462)
- [`number\decimal\mpd_log10`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4476)
- [`number\decimal\mpd_logb`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4490)
- [`number\decimal\mpd_pow`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4884)
- [`number\decimal\mpd_qexp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5390)
- [`number\decimal\mpd_qinvroot`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5642)
- [`number\decimal\mpd_qln`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5657)
- [`number\decimal\mpd_qln10`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5672)
- [`number\decimal\mpd_qlog10`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5686)
- [`number\decimal\mpd_qlogb`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5701)
- [`number\decimal\mpd_qpow`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6033)
- [`number\decimal\mpd_qsqrt`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6577)
- [`number\decimal\mpd_sqrt`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7458)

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

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3489)
- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4419)
- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5482)
- [`number\decimal\mpd_powmod`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4899)
- [`number\decimal\mpd_qpowmod`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6049)
- [`number\decimal\mpd_reduce`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6866)

[All operator groups](../operators.en.md)
