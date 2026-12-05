# Десятичная арифметика

Десятичная арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Десятичное значение хранит коэффициент и степень десяти. Контекст задаёт точность, округление и состояние ошибок. Фиксированные форматы decimal32/64/128 и значения с управляемой точностью используют разные семейства операций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5575) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L10031) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L16099)
- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L16149)
- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L16156)
- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L16161)
- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L16176)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `n` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L16180)
- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L16215)
- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L16223)
- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L16227)
- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L16238)
- [`number\decimal\and`](../../docs/core_catalog/bindings/number.lm2#L16057)
- [`number\decimal\or`](../../docs/core_catalog/bindings/number.lm2#L16458)
- [`number\decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L16473)
- [`number\decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L16510)
- [`number\decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L16535)
- [`number\decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L16547)
- [`number\decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L16569)
- [`number\decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L16570)
- [`number\decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L16571)
- [`number\decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L16572)
- [`number\decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L16573)
- [`number\decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L16590)
- [`number\decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L16599)
- [`number\decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L16629)
- [`number\decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L16630)
- [`number\decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L16631)
- [`number\decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L16632)
- [`number\decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L16661)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L16244)
- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L16293)
- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L16300)
- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L16305)
- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L16319)


<a id="purpose-rounding"></a>
## Округление и точность


<a id="family-decimal64-2"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L16100)
- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L16146)
- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L16147)
- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L16148)
- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L16151)
- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L16158)
- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L16354)


<a id="family-precision-2"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L16211)
- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L16212)
- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L16213)
- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L16214)
- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L16218)
- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L16222)
- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L16225)
- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L16236)
- [`number\decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L16063)
- [`number\decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L16064)
- [`number\decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L16380)
- [`number\decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L16381)
- [`number\decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L16455)
- [`number\decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L16456)
- [`number\decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L16457)
- [`number\decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L16474)
- [`number\decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L16497)
- [`number\decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L16498)
- [`number\decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L16532)
- [`number\decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L16533)
- [`number\decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L16534)
- [`number\decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L16539)
- [`number\decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L16540)
- [`number\decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L16543)
- [`number\decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L16544)
- [`number\decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L16550)
- [`number\decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L16588)
- [`number\decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L16589)
- [`number\decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L16596)
- [`number\decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L16603)
- [`number\decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L16656)


<a id="family-decimal128-2"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L16245)
- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L16290)
- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L16291)
- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L16292)
- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L16295)
- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L16302)
- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L16340)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1`, `arg2` — В `decimal32Canonical` `arg1` — число назначения, `arg2` — исходное число.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L16347)


<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp`, `base` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст задаёт точность, округление и диапазон экспоненты. |
| `status` | Место для флагов завершения quiet-форм `mpd_q*`. |

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L16139)
- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L16193)
- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L16202)
- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L16203)
- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L16204)
- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L16217)
- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L16228)
- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L16283)
- [`number\decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L16055)
- [`number\decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L16376)
- [`number\decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L16377)
- [`number\decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L16400)
- [`number\decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L16405)
- [`number\decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L16431)
- [`number\decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L16432)
- [`number\decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L16433)
- [`number\decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L16461)
- [`number\decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L16494)
- [`number\decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L16511)
- [`number\decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L16512)
- [`number\decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L16513)
- [`number\decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L16514)
- [`number\decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L16515)
- [`number\decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L16537)
- [`number\decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L16574)
- [`number\decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L16637)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp`, `base`, `mod` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст задаёт точность, округление и диапазон экспоненты. |
| `status` | Место для флагов завершения quiet-форм `mpd_q*`. |

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L16153)
- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L16219)
- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L16297)
- [`number\decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L16462)
- [`number\decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L16538)
- [`number\decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L16593)

[Все группы операторов](../operators.ru.md)
