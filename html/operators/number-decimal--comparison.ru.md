# Сравнение и классификация чисел

Сравнение и классификация чисел — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Сравнение численных значений, классификация и полный порядок представлений отвечают на разные вопросы. Методы учитывают специальные значения, в том числе NaN и бесконечности; варианты total order задают порядок и для таких представлений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5575) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L10031) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number\decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L16101)
- [`number\decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L16103)
- [`number\decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L16104)
- [`number\decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L16105)
- [`number\decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L16106)
- [`number\decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L16110)
- [`number\decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L16125)
- [`number\decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L16126)
- [`number\decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L16127)
- [`number\decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L16128)
- [`number\decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L16129)
- [`number\decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L16130)
- [`number\decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L16131)
- [`number\decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L16132)
- [`number\decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L16133)
- [`number\decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L16134)
- [`number\decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L16135)
- [`number\decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L16136)
- [`number\decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L16137)
- [`number\decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L16138)
- [`number\decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L16140)
- [`number\decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L16141)
- [`number\decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L16142)
- [`number\decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L16143)
- [`number\decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L16144)
- [`number\decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L16157)
- [`number\decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L16357)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |
| `a`, `b`, `dec`, `result`, `nanresult` | В mpdecimal `a`/`b` — сравниваемые значения, `dec` — значение предиката; `result` получает десятичный результат, `nanresult` — результат сравнения с NaN. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L16181)
- [`number\decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L16183)
- [`number\decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L16184)
- [`number\decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L16185)
- [`number\decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L16186)
- [`number\decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L16190)
- [`number\decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L16200)
- [`number\decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L16201)
- [`number\decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L16205)
- [`number\decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L16206)
- [`number\decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L16207)
- [`number\decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L16208)
- [`number\decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L16209)
- [`number\decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L16224)
- [`number\decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L16065)
- [`number\decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L16066)
- [`number\decimal\class`](../../docs/core_catalog/bindings/number.lm2#L16067)
- [`number\decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L16069)
- [`number\decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L16070)
- [`number\decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L16071)
- [`number\decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L16072)
- [`number\decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L16073)
- [`number\decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L16074)
- [`number\decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L16075)
- [`number\decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L16080)
- [`number\decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L16406)
- [`number\decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L16407)
- [`number\decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L16408)
- [`number\decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L16409)
- [`number\decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L16410)
- [`number\decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L16411)
- [`number\decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L16412)
- [`number\decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L16413)
- [`number\decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L16414)
- [`number\decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L16415)
- [`number\decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L16416)
- [`number\decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L16417)
- [`number\decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L16418)
- [`number\decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L16419)
- [`number\decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L16420)
- [`number\decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L16421)
- [`number\decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L16422)
- [`number\decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L16423)
- [`number\decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L16424)
- [`number\decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L16425)
- [`number\decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L16426)
- [`number\decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L16427)
- [`number\decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L16428)
- [`number\decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L16429)
- [`number\decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L16430)
- [`number\decimal\max`](../../docs/core_catalog/bindings/number.lm2#L16437)
- [`number\decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L16438)
- [`number\decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L16439)
- [`number\decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L16440)
- [`number\decimal\min`](../../docs/core_catalog/bindings/number.lm2#L16441)
- [`number\decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L16442)
- [`number\decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L16443)
- [`number\decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L16444)
- [`number\decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L16475)
- [`number\decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L16476)
- [`number\decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L16477)
- [`number\decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L16478)
- [`number\decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L16479)
- [`number\decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L16516)
- [`number\decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L16517)
- [`number\decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L16518)
- [`number\decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L16519)
- [`number\decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L16520)
- [`number\decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L16521)
- [`number\decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L16602)
- [`number\decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L16633)
- [`number\decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L16634)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number\decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L16246)
- [`number\decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L16248)
- [`number\decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L16249)
- [`number\decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L16250)
- [`number\decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L16251)
- [`number\decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L16255)
- [`number\decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L16269)
- [`number\decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L16270)
- [`number\decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L16271)
- [`number\decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L16272)
- [`number\decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L16273)
- [`number\decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L16274)
- [`number\decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L16275)
- [`number\decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L16276)
- [`number\decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L16277)
- [`number\decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L16278)
- [`number\decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L16279)
- [`number\decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L16280)
- [`number\decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L16281)
- [`number\decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L16282)
- [`number\decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L16284)
- [`number\decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L16285)
- [`number\decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L16286)
- [`number\decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L16287)
- [`number\decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L16288)
- [`number\decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L16301)
- [`number\decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L16343)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число.

- [`number\decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L16350)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
