# Десятичная арифметика

Десятичная арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md)

Группа: `number\decimal`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | [Каталог](../../docs/core_catalog/catalog/base_decnumber.lmx) |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mpdecimal.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Преобразование и форматирование](number-decimal--conversion.ru.md) | 202 |
| [Сравнение и классификация чисел](number-decimal--comparison.ru.md) | 127 |
| [Арифметика](number-decimal--arithmetic.ru.md) | 115 |
| [Контексты, память и диагностика](number-decimal--context.ru.md) | 63 |

## Содержание

- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Делимость, простые числа и комбинаторика](#purpose-number-theory)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/catalog/base_decnumber.lmx#L129)
- [`number\decimal\decDoubleOr`](../../docs/core_catalog/catalog/base_decnumber.lmx#L180)
- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L187)
- [`number\decimal\decDoubleShift`](../../docs/core_catalog/catalog/base_decnumber.lmx#L192)
- [`number\decimal\decDoubleXor`](../../docs/core_catalog/catalog/base_decnumber.lmx#L208)
- [`number\decimal\decNumberAnd`](../../docs/core_catalog/catalog/base_decnumber.lmx#L212)
- [`number\decimal\decNumberOr`](../../docs/core_catalog/catalog/base_decnumber.lmx#L256)
- [`number\decimal\decNumberRotate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L265)
- [`number\decimal\decNumberShift`](../../docs/core_catalog/catalog/base_decnumber.lmx#L269)
- [`number\decimal\decNumberXor`](../../docs/core_catalog/catalog/base_decnumber.lmx#L280)
- [`number\decimal\decQuadAnd`](../../docs/core_catalog/catalog/base_decnumber.lmx#L286)
- [`number\decimal\decQuadOr`](../../docs/core_catalog/catalog/base_decnumber.lmx#L336)
- [`number\decimal\decQuadRotate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L343)
- [`number\decimal\decQuadShift`](../../docs/core_catalog/catalog/base_decnumber.lmx#L348)
- [`number\decimal\decQuadXor`](../../docs/core_catalog/catalog/base_decnumber.lmx#L363)
- [`number\decimal\mpd_and`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L69)
- [`number\decimal\mpd_or`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L195)
- [`number\decimal\mpd_qand`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L210)
- [`number\decimal\mpd_qinvert`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L247)
- [`number\decimal\mpd_qor`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L272)
- [`number\decimal\mpd_qrotate`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L284)
- [`number\decimal\mpd_qshift`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L306)
- [`number\decimal\mpd_qshiftl`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L307)
- [`number\decimal\mpd_qshiftn`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L308)
- [`number\decimal\mpd_qshiftr`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L309)
- [`number\decimal\mpd_qshiftr_inplace`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L310)
- [`number\decimal\mpd_qxor`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L327)
- [`number\decimal\mpd_rotate`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L337)
- [`number\decimal\mpd_shift`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L367)
- [`number\decimal\mpd_shiftl`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L368)
- [`number\decimal\mpd_shiftn`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L369)
- [`number\decimal\mpd_shiftr`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L370)
- [`number\decimal\mpd_xor`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L400)

<a id="purpose-rounding"></a>
## Округление и точность

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/catalog/base_decnumber.lmx#L130)
- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L177)
- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L178)
- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/catalog/base_decnumber.lmx#L179)
- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/catalog/base_decnumber.lmx#L182)
- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L189)
- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L252)
- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L253)
- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/catalog/base_decnumber.lmx#L254)
- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/catalog/base_decnumber.lmx#L255)
- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/catalog/base_decnumber.lmx#L259)
- [`number\decimal\decNumberRescale`](../../docs/core_catalog/catalog/base_decnumber.lmx#L264)
- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L267)
- [`number\decimal\decNumberTrim`](../../docs/core_catalog/catalog/base_decnumber.lmx#L278)
- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/catalog/base_decnumber.lmx#L287)
- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L333)
- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L334)
- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/catalog/base_decnumber.lmx#L335)
- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/catalog/base_decnumber.lmx#L338)
- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L345)
- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/catalog/base_decnumber.lmx#L386)
- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/catalog/base_decnumber.lmx#L393)
- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/catalog/base_decnumber.lmx#L400)
- [`number\decimal\mpd_canonical`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L76)
- [`number\decimal\mpd_ceil`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L77)
- [`number\decimal\mpd_finalize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L115)
- [`number\decimal\mpd_floor`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L116)
- [`number\decimal\mpd_next_minus`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L192)
- [`number\decimal\mpd_next_plus`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L193)
- [`number\decimal\mpd_next_toward`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L194)
- [`number\decimal\mpd_qceil`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L211)
- [`number\decimal\mpd_qfinalize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L234)
- [`number\decimal\mpd_qfloor`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L235)
- [`number\decimal\mpd_qnext_minus`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L269)
- [`number\decimal\mpd_qnext_plus`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L270)
- [`number\decimal\mpd_qnext_toward`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L271)
- [`number\decimal\mpd_qquantize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L276)
- [`number\decimal\mpd_qreduce`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L277)
- [`number\decimal\mpd_qrescale`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L280)
- [`number\decimal\mpd_qrescale_fmt`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L281)
- [`number\decimal\mpd_qscaleb`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L287)
- [`number\decimal\mpd_qtrunc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L325)
- [`number\decimal\mpd_quantize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L326)
- [`number\decimal\mpd_rescale`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L334)
- [`number\decimal\mpd_scaleb`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L341)
- [`number\decimal\mpd_trunc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L395)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L170)
- [`number\decimal\decNumberExp`](../../docs/core_catalog/catalog/base_decnumber.lmx#L225)
- [`number\decimal\decNumberLn`](../../docs/core_catalog/catalog/base_decnumber.lmx#L243)
- [`number\decimal\decNumberLog10`](../../docs/core_catalog/catalog/base_decnumber.lmx#L244)
- [`number\decimal\decNumberLogB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L245)
- [`number\decimal\decNumberPower`](../../docs/core_catalog/catalog/base_decnumber.lmx#L258)
- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/catalog/base_decnumber.lmx#L270)
- [`number\decimal\decQuadLogB`](../../docs/core_catalog/catalog/base_decnumber.lmx#L326)
- [`number\decimal\mpd_adjexp`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L67)
- [`number\decimal\mpd_exp`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L111)
- [`number\decimal\mpd_exp_digits`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L112)
- [`number\decimal\mpd_ieee_context`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L136)
- [`number\decimal\mpd_invroot`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L141)
- [`number\decimal\mpd_ln`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L167)
- [`number\decimal\mpd_log10`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L168)
- [`number\decimal\mpd_logb`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L169)
- [`number\decimal\mpd_pow`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L198)
- [`number\decimal\mpd_qexp`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L231)
- [`number\decimal\mpd_qinvroot`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L248)
- [`number\decimal\mpd_qln`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L249)
- [`number\decimal\mpd_qln10`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L250)
- [`number\decimal\mpd_qlog10`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L251)
- [`number\decimal\mpd_qlogb`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L252)
- [`number\decimal\mpd_qpow`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L274)
- [`number\decimal\mpd_qsqrt`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L311)
- [`number\decimal\mpd_sqrt`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L375)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/catalog/base_decnumber.lmx#L184)
- [`number\decimal\decNumberReduce`](../../docs/core_catalog/catalog/base_decnumber.lmx#L261)
- [`number\decimal\decQuadReduce`](../../docs/core_catalog/catalog/base_decnumber.lmx#L340)
- [`number\decimal\mpd_powmod`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L199)
- [`number\decimal\mpd_qpowmod`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L275)
- [`number\decimal\mpd_reduce`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L331)

[Все группы операторов](../operators.ru.md)
