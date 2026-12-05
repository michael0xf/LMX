# Преобразование и форматирование

Преобразование и форматирование — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

Выберите исходное и целевое представления: текст, целое число, упакованный десятичный формат или значение с управляемой точностью. Размер выходного буфера и контекст округления относятся к выбранному преобразованию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-context"></a>
### Контекст и состояние

- `number\decimal\decContextGetRounding`
- `number\decimal\decContextGetStatus`
- `number\decimal\decContextSetRounding`
- `number\decimal\decContextSetStatus`
- `number\decimal\decContextSetStatusFromString`
- `number\decimal\decContextSetStatusFromStringQuiet`
- `number\decimal\decContextSetStatusQuiet`
- `number\decimal\decContextStatusToString`
- `number\decimal\decContextTestEndian`


<a id="family-decimal64"></a>
### Формат decimal64

- `number\decimal\decDoubleClassString`
- `number\decimal\decDoubleFromBCD`
- `number\decimal\decDoubleFromInt32`
- `number\decimal\decDoubleFromPacked`
- `number\decimal\decDoubleFromPackedChecked`
- `number\decimal\decDoubleFromString`
- `number\decimal\decDoubleFromUInt32`
- `number\decimal\decDoubleFromWider`
- `number\decimal\decDoubleGetCoefficient`
- `number\decimal\decDoubleGetExponent`
- `number\decimal\decDoubleSetCoefficient`
- `number\decimal\decDoubleSetExponent`
- `number\decimal\decDoubleShow`
- `number\decimal\decDoubleToBCD`
- `number\decimal\decDoubleToEngString`
- `number\decimal\decDoubleToInt32`
- `number\decimal\decDoubleToInt32Exact`
- `number\decimal\decDoubleToIntegralExact`
- `number\decimal\decDoubleToIntegralValue`
- `number\decimal\decDoubleToPacked`
- `number\decimal\decDoubleToString`
- `number\decimal\decDoubleToUInt32`
- `number\decimal\decDoubleToUInt32Exact`
- `number\decimal\decDoubleToWider`
- `number\decimal\decimal64FromNumber`
- `number\decimal\decimal64FromString`
- `number\decimal\decimal64ToEngString`
- `number\decimal\decimal64ToNumber`
- `number\decimal\decimal64ToString`


<a id="family-precision"></a>
### Управляемая точность

- `number\decimal\decNumberClassToString`
- `number\decimal\decNumberFromInt32`
- `number\decimal\decNumberFromString`
- `number\decimal\decNumberFromUInt32`
- `number\decimal\decNumberGetBCD`
- `number\decimal\decNumberSetBCD`
- `number\decimal\decNumberToEngString`
- `number\decimal\decNumberToInt32`
- `number\decimal\decNumberToIntegralExact`
- `number\decimal\decNumberToIntegralValue`
- `number\decimal\decNumberToString`
- `number\decimal\decNumberToUInt32`
- `number\decimal\decPackedFromNumber`
- `number\decimal\decPackedToNumber`
- `number\decimal\decShowNum`
- `number\decimal\mpd_as_uint128_triple`
- `number\decimal\mpd_digits_to_size`
- `number\decimal\mpd_export_u16`
- `number\decimal\mpd_export_u32`
- `number\decimal\mpd_format`
- `number\decimal\mpd_fprint`
- `number\decimal\mpd_from_uint128_triple`
- `number\decimal\mpd_get_i32`
- `number\decimal\mpd_get_i64`
- `number\decimal\mpd_get_ssize`
- `number\decimal\mpd_get_u32`
- `number\decimal\mpd_get_u64`
- `number\decimal\mpd_get_uint`
- `number\decimal\mpd_getclamp`
- `number\decimal\mpd_getcr`
- `number\decimal\mpd_getemax`
- `number\decimal\mpd_getemin`
- `number\decimal\mpd_getprec`
- `number\decimal\mpd_getround`
- `number\decimal\mpd_getstatus`
- `number\decimal\mpd_gettraps`
- `number\decimal\mpd_import_u16`
- `number\decimal\mpd_import_u32`
- `number\decimal\mpd_lsnprint_flags`
- `number\decimal\mpd_lsnprint_signals`
- `number\decimal\mpd_parse_fmt_str`
- `number\decimal\mpd_print`
- `number\decimal\mpd_qexport_u16`
- `number\decimal\mpd_qexport_u32`
- `number\decimal\mpd_qformat`
- `number\decimal\mpd_qformat_spec`
- `number\decimal\mpd_qget_i32`
- `number\decimal\mpd_qget_i64`
- `number\decimal\mpd_qget_ssize`
- `number\decimal\mpd_qget_u32`
- `number\decimal\mpd_qget_u64`
- `number\decimal\mpd_qget_uint`
- `number\decimal\mpd_qimport_u16`
- `number\decimal\mpd_qimport_u32`
- `number\decimal\mpd_qround_to_int`
- `number\decimal\mpd_qround_to_intx`
- `number\decimal\mpd_qset_i32`
- `number\decimal\mpd_qset_i64`
- `number\decimal\mpd_qset_i64_exact`
- `number\decimal\mpd_qset_ssize`
- `number\decimal\mpd_qset_string`
- `number\decimal\mpd_qset_string_exact`
- `number\decimal\mpd_qset_u32`
- `number\decimal\mpd_qset_u64`
- `number\decimal\mpd_qset_u64_exact`
- `number\decimal\mpd_qset_uint`
- `number\decimal\mpd_qsetclamp`
- `number\decimal\mpd_qsetcr`
- `number\decimal\mpd_qsetemax`
- `number\decimal\mpd_qsetemin`
- `number\decimal\mpd_qsetprec`
- `number\decimal\mpd_qsetround`
- `number\decimal\mpd_qsetstatus`
- `number\decimal\mpd_qsettraps`
- `number\decimal\mpd_qsset_i32`
- `number\decimal\mpd_qsset_i64`
- `number\decimal\mpd_qsset_ssize`
- `number\decimal\mpd_qsset_u32`
- `number\decimal\mpd_qsset_u64`
- `number\decimal\mpd_qsset_uint`
- `number\decimal\mpd_round_to_int`
- `number\decimal\mpd_round_to_intx`
- `number\decimal\mpd_set_const_data`
- `number\decimal\mpd_set_dynamic`
- `number\decimal\mpd_set_dynamic_data`
- `number\decimal\mpd_set_flags`
- `number\decimal\mpd_set_i32`
- `number\decimal\mpd_set_i64`
- `number\decimal\mpd_set_infinity`
- `number\decimal\mpd_set_negative`
- `number\decimal\mpd_set_positive`
- `number\decimal\mpd_set_qnan`
- `number\decimal\mpd_set_shared_data`
- `number\decimal\mpd_set_sign`
- `number\decimal\mpd_set_snan`
- `number\decimal\mpd_set_ssize`
- `number\decimal\mpd_set_static`
- `number\decimal\mpd_set_static_data`
- `number\decimal\mpd_set_string`
- `number\decimal\mpd_set_u32`
- `number\decimal\mpd_set_u64`
- `number\decimal\mpd_set_uint`
- `number\decimal\mpd_setdigits`
- `number\decimal\mpd_seterror`
- `number\decimal\mpd_setminalloc`
- `number\decimal\mpd_setspecial`
- `number\decimal\mpd_snprint_flags`
- `number\decimal\mpd_sset_i32`
- `number\decimal\mpd_sset_i64`
- `number\decimal\mpd_sset_ssize`
- `number\decimal\mpd_sset_u32`
- `number\decimal\mpd_sset_u64`
- `number\decimal\mpd_sset_uint`
- `number\decimal\mpd_to_eng`
- `number\decimal\mpd_to_eng_size`
- `number\decimal\mpd_to_sci`
- `number\decimal\mpd_to_sci_size`


<a id="family-decimal128"></a>
### Формат decimal128

- `number\decimal\decQuadClassString`
- `number\decimal\decQuadFromBCD`
- `number\decimal\decQuadFromInt32`
- `number\decimal\decQuadFromPacked`
- `number\decimal\decQuadFromPackedChecked`
- `number\decimal\decQuadFromString`
- `number\decimal\decQuadFromUInt32`
- `number\decimal\decQuadGetCoefficient`
- `number\decimal\decQuadGetExponent`
- `number\decimal\decQuadSetCoefficient`
- `number\decimal\decQuadSetExponent`
- `number\decimal\decQuadShow`
- `number\decimal\decQuadToBCD`
- `number\decimal\decQuadToEngString`
- `number\decimal\decQuadToInt32`
- `number\decimal\decQuadToInt32Exact`
- `number\decimal\decQuadToIntegralExact`
- `number\decimal\decQuadToIntegralValue`
- `number\decimal\decQuadToPacked`
- `number\decimal\decQuadToString`
- `number\decimal\decQuadToUInt32`
- `number\decimal\decQuadToUInt32Exact`
- `number\decimal\decimal128FromNumber`
- `number\decimal\decimal128FromString`
- `number\decimal\decimal128ToEngString`
- `number\decimal\decimal128ToNumber`
- `number\decimal\decimal128ToString`


<a id="family-decimal32"></a>
### Формат decimal32

- `number\decimal\decSingleFromBCD`
- `number\decimal\decSingleFromPacked`
- `number\decimal\decSingleFromPackedChecked`
- `number\decimal\decSingleFromString`
- `number\decimal\decSingleFromWider`
- `number\decimal\decSingleGetCoefficient`
- `number\decimal\decSingleGetExponent`
- `number\decimal\decSingleSetCoefficient`
- `number\decimal\decSingleSetExponent`
- `number\decimal\decSingleShow`
- `number\decimal\decSingleToBCD`
- `number\decimal\decSingleToEngString`
- `number\decimal\decSingleToPacked`
- `number\decimal\decSingleToString`
- `number\decimal\decSingleToWider`
- `number\decimal\decimal32FromNumber`
- `number\decimal\decimal32FromString`
- `number\decimal\decimal32ToEngString`
- `number\decimal\decimal32ToNumber`
- `number\decimal\decimal32ToString`


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
