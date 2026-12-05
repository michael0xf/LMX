# Сравнение и классификация чисел

Сравнение и классификация чисел — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Сравнение численных значений, классификация и полный порядок представлений отвечают на разные вопросы. Методы учитывают специальные значения, в том числе NaN и бесконечности; варианты total order задают порядок и для таких представлений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5005) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L8901) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number\decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L6110)
- [`number\decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L5707)
- [`number\decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5712)
- [`number\decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L6423)
- [`number\decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L6428)
- [`number\decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L6433)
- [`number\decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6130)
- [`number\decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6135)
- [`number\decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6140)
- [`number\decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6145)
- [`number\decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6150)
- [`number\decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6155)
- [`number\decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6160)
- [`number\decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6165)
- [`number\decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6170)
- [`number\decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6175)
- [`number\decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6180)
- [`number\decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6185)
- [`number\decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6190)
- [`number\decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6195)
- [`number\decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L5727)
- [`number\decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5732)
- [`number\decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L5737)
- [`number\decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L5742)
- [`number\decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L5514)
- [`number\decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6361)
- [`number\decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6510)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |
| `a`, `b`, `dec`, `result`, `nanresult` | В mpdecimal `a`/`b` — сравниваемые значения, `dec` — значение предиката; `result` получает десятичный результат, `nanresult` — результат сравнения с NaN. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L5249)
- [`number\decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L5812)
- [`number\decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5817)
- [`number\decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5822)
- [`number\decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5827)
- [`number\decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L6438)
- [`number\decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L5259)
- [`number\decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L5264)
- [`number\decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L5842)
- [`number\decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5847)
- [`number\decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L5852)
- [`number\decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L5857)
- [`number\decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5574)
- [`number\decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6443)
- [`number\decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L11170)
- [`number\decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L11063)
- [`number\decimal\class`](../../docs/core_catalog/bindings/number.lm2#L10577)
- [`number\decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L10561)
- [`number\decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10539)
- [`number\decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10544)
- [`number\decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L11068)
- [`number\decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L11073)
- [`number\decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L11021)
- [`number\decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L11026)
- [`number\decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L11078)
- [`number\decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10717)
- [`number\decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10722)
- [`number\decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10727)
- [`number\decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10732)
- [`number\decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L10737)
- [`number\decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L10742)
- [`number\decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10747)
- [`number\decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L10752)
- [`number\decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L10757)
- [`number\decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L10762)
- [`number\decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L10853)
- [`number\decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L10767)
- [`number\decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10772)
- [`number\decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L11369)
- [`number\decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L10777)
- [`number\decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L10782)
- [`number\decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10787)
- [`number\decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L10792)
- [`number\decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L10797)
- [`number\decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L10802)
- [`number\decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L10807)
- [`number\decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10812)
- [`number\decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L10858)
- [`number\decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L10817)
- [`number\decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10822)
- [`number\decimal\max`](../../docs/core_catalog/bindings/number.lm2#L11083)
- [`number\decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L11088)
- [`number\decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L11308)
- [`number\decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L10687)
- [`number\decimal\min`](../../docs/core_catalog/bindings/number.lm2#L11093)
- [`number\decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L11098)
- [`number\decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L10923)
- [`number\decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L11225)
- [`number\decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L9875)
- [`number\decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L10001)
- [`number\decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L9797)
- [`number\decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L10063)
- [`number\decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L10068)
- [`number\decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L10073)
- [`number\decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L10078)
- [`number\decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L9836)
- [`number\decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L10083)
- [`number\decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L10088)
- [`number\decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L9946)
- [`number\decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10549)
- [`number\decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L10837)
- [`number\decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L11009)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number\decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6220)
- [`number\decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5937)
- [`number\decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5942)
- [`number\decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L6448)
- [`number\decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L6453)
- [`number\decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L6458)
- [`number\decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6240)
- [`number\decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6245)
- [`number\decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6250)
- [`number\decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6255)
- [`number\decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6260)
- [`number\decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6265)
- [`number\decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6270)
- [`number\decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6275)
- [`number\decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6280)
- [`number\decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6285)
- [`number\decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6290)
- [`number\decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6295)
- [`number\decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6300)
- [`number\decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6305)
- [`number\decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5957)
- [`number\decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5962)
- [`number\decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5967)
- [`number\decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5972)
- [`number\decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5634)
- [`number\decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6406)
- [`number\decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6500)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число.

- [`number\decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6505)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
