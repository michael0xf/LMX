# Десятичная арифметика

Десятичная арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md)

Группа: `number\decimal`.

Десятичное значение хранит коэффициент и степень десяти. Контекст задаёт точность, округление и состояние ошибок. Фиксированные форматы decimal32/64/128 и значения с управляемой точностью используют разные семейства операций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Преобразование и форматирование](number-decimal--conversion.ru.md) | 202 |
| [Сравнение и классификация чисел](number-decimal--comparison.ru.md) | 127 |
| [Арифметика](number-decimal--arithmetic.ru.md) | 114 |
| [Контексты, память и диагностика](number-decimal--context.ru.md) | 64 |

## Содержание

- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Делимость, простые числа и комбинаторика](#purpose-number-theory)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги


<a id="family-decimal64"></a>
### Формат decimal64

- `number\decimal\decDoubleAnd`
- `number\decimal\decDoubleOr`
- `number\decimal\decDoubleRotate`
- `number\decimal\decDoubleShift`
- `number\decimal\decDoubleXor`


<a id="family-precision"></a>
### Управляемая точность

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
### Формат decimal128

- `number\decimal\decQuadAnd`
- `number\decimal\decQuadOr`
- `number\decimal\decQuadRotate`
- `number\decimal\decQuadShift`
- `number\decimal\decQuadXor`


<a id="purpose-rounding"></a>
## Округление и точность


<a id="family-decimal64-2"></a>
### Формат decimal64

- `number\decimal\decDoubleCanonical`
- `number\decimal\decDoubleNextMinus`
- `number\decimal\decDoubleNextPlus`
- `number\decimal\decDoubleNextToward`
- `number\decimal\decDoubleQuantize`
- `number\decimal\decDoubleScaleB`
- `number\decimal\decimal64Canonical`


<a id="family-precision-2"></a>
### Управляемая точность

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
### Формат decimal128

- `number\decimal\decQuadCanonical`
- `number\decimal\decQuadNextMinus`
- `number\decimal\decQuadNextPlus`
- `number\decimal\decQuadNextToward`
- `number\decimal\decQuadQuantize`
- `number\decimal\decQuadScaleB`
- `number\decimal\decimal128Canonical`


<a id="family-decimal32"></a>
### Формат decimal32

- `number\decimal\decimal32Canonical`


<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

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
## Делимость, простые числа и комбинаторика

- `number\decimal\decDoubleReduce`
- `number\decimal\decNumberReduce`
- `number\decimal\decQuadReduce`
- `number\decimal\mpd_powmod`
- `number\decimal\mpd_qpowmod`
- `number\decimal\mpd_reduce`

[Все группы операторов](../operators.ru.md)
