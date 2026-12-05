# Сравнение и классификация чисел

Сравнение и классификация чисел — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

Сравнение численных значений, классификация и полный порядок представлений отвечают на разные вопросы. Методы учитывают специальные значения, в том числе NaN и бесконечности; варианты total order задают порядок и для таких представлений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-decimal64"></a>
### Формат decimal64

- `number\decimal\decDoubleClass`
- `number\decimal\decDoubleCompare`
- `number\decimal\decDoubleCompareSignal`
- `number\decimal\decDoubleCompareTotal`
- `number\decimal\decDoubleCompareTotalMag`
- `number\decimal\decDoubleCopySign`
- `number\decimal\decDoubleIsCanonical`
- `number\decimal\decDoubleIsFinite`
- `number\decimal\decDoubleIsInfinite`
- `number\decimal\decDoubleIsInteger`
- `number\decimal\decDoubleIsLogical`
- `number\decimal\decDoubleIsNaN`
- `number\decimal\decDoubleIsNegative`
- `number\decimal\decDoubleIsNormal`
- `number\decimal\decDoubleIsPositive`
- `number\decimal\decDoubleIsSignaling`
- `number\decimal\decDoubleIsSignalling`
- `number\decimal\decDoubleIsSigned`
- `number\decimal\decDoubleIsSubnormal`
- `number\decimal\decDoubleIsZero`
- `number\decimal\decDoubleMax`
- `number\decimal\decDoubleMaxMag`
- `number\decimal\decDoubleMin`
- `number\decimal\decDoubleMinMag`
- `number\decimal\decDoubleMinus`
- `number\decimal\decDoubleSameQuantum`
- `number\decimal\decimal64IsCanonical`


<a id="family-precision"></a>
### Управляемая точность

- `number\decimal\decNumberClass`
- `number\decimal\decNumberCompare`
- `number\decimal\decNumberCompareSignal`
- `number\decimal\decNumberCompareTotal`
- `number\decimal\decNumberCompareTotalMag`
- `number\decimal\decNumberCopySign`
- `number\decimal\decNumberIsNormal`
- `number\decimal\decNumberIsSubnormal`
- `number\decimal\decNumberMax`
- `number\decimal\decNumberMaxMag`
- `number\decimal\decNumberMin`
- `number\decimal\decNumberMinMag`
- `number\decimal\decNumberMinus`
- `number\decimal\decNumberSameQuantum`
- `number\decimal\mpd_check_nan`
- `number\decimal\mpd_check_nans`
- `number\decimal\mpd_class`
- `number\decimal\mpd_cmp`
- `number\decimal\mpd_cmp_total`
- `number\decimal\mpd_cmp_total_mag`
- `number\decimal\mpd_compare`
- `number\decimal\mpd_compare_signal`
- `number\decimal\mpd_compare_total`
- `number\decimal\mpd_compare_total_mag`
- `number\decimal\mpd_copy_sign`
- `number\decimal\mpd_iscanonical`
- `number\decimal\mpd_isconst_data`
- `number\decimal\mpd_isdynamic`
- `number\decimal\mpd_isdynamic_data`
- `number\decimal\mpd_iseven`
- `number\decimal\mpd_isfinite`
- `number\decimal\mpd_isinfinite`
- `number\decimal\mpd_isinteger`
- `number\decimal\mpd_isnan`
- `number\decimal\mpd_isnegative`
- `number\decimal\mpd_isnormal`
- `number\decimal\mpd_isodd`
- `number\decimal\mpd_isoddcoeff`
- `number\decimal\mpd_isoddword`
- `number\decimal\mpd_ispositive`
- `number\decimal\mpd_isqnan`
- `number\decimal\mpd_isshared_data`
- `number\decimal\mpd_issigned`
- `number\decimal\mpd_issnan`
- `number\decimal\mpd_isspecial`
- `number\decimal\mpd_isstatic`
- `number\decimal\mpd_isstatic_data`
- `number\decimal\mpd_issubnormal`
- `number\decimal\mpd_iszero`
- `number\decimal\mpd_iszerocoeff`
- `number\decimal\mpd_max`
- `number\decimal\mpd_max_mag`
- `number\decimal\mpd_maxcoeff`
- `number\decimal\mpd_maxcontext`
- `number\decimal\mpd_min`
- `number\decimal\mpd_min_mag`
- `number\decimal\mpd_minalloc`
- `number\decimal\mpd_minus`
- `number\decimal\mpd_qcheck_nan`
- `number\decimal\mpd_qcheck_nans`
- `number\decimal\mpd_qcmp`
- `number\decimal\mpd_qcompare`
- `number\decimal\mpd_qcompare_signal`
- `number\decimal\mpd_qmax`
- `number\decimal\mpd_qmax_mag`
- `number\decimal\mpd_qmaxcoeff`
- `number\decimal\mpd_qmin`
- `number\decimal\mpd_qmin_mag`
- `number\decimal\mpd_qminus`
- `number\decimal\mpd_same_quantum`
- `number\decimal\mpd_sign`
- `number\decimal\mpd_signcpy`


<a id="family-decimal128"></a>
### Формат decimal128

- `number\decimal\decQuadClass`
- `number\decimal\decQuadCompare`
- `number\decimal\decQuadCompareSignal`
- `number\decimal\decQuadCompareTotal`
- `number\decimal\decQuadCompareTotalMag`
- `number\decimal\decQuadCopySign`
- `number\decimal\decQuadIsCanonical`
- `number\decimal\decQuadIsFinite`
- `number\decimal\decQuadIsInfinite`
- `number\decimal\decQuadIsInteger`
- `number\decimal\decQuadIsLogical`
- `number\decimal\decQuadIsNaN`
- `number\decimal\decQuadIsNegative`
- `number\decimal\decQuadIsNormal`
- `number\decimal\decQuadIsPositive`
- `number\decimal\decQuadIsSignaling`
- `number\decimal\decQuadIsSignalling`
- `number\decimal\decQuadIsSigned`
- `number\decimal\decQuadIsSubnormal`
- `number\decimal\decQuadIsZero`
- `number\decimal\decQuadMax`
- `number\decimal\decQuadMaxMag`
- `number\decimal\decQuadMin`
- `number\decimal\decQuadMinMag`
- `number\decimal\decQuadMinus`
- `number\decimal\decQuadSameQuantum`
- `number\decimal\decimal128IsCanonical`


<a id="family-decimal32"></a>
### Формат decimal32

- `number\decimal\decimal32IsCanonical`


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
