# Преобразование и форматирование

Преобразование и форматирование — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Выберите исходное и целевое представления: текст, целое число, упакованный десятичный формат или значение с управляемой точностью. Размер выходного буфера и контекст округления относятся к выбранному преобразованию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5575) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L10031) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Контекст для чтения/изменения режима округления и состояния. |
| `arg2` | Новое округление, флаги состояния либо их текстовое имя согласно `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L16083)
- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L16084)
- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L16087)
- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L16088)
- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L16089)
- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L16090)
- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L16091)
- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L16092)
- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L16093)


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L16102)
- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L16115)
- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L16116)
- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L16117)
- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L16118)
- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L16119)
- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L16120)
- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L16121)
- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16122)
- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L16123)
- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16159)
- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L16160)
- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L16162)
- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L16164)
- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L16165)
- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L16166)
- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L16167)
- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L16168)
- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L16169)
- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L16170)
- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L16171)
- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L16172)
- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L16173)
- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L16174)
- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L16355)
- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L16356)
- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L16358)
- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L16359)
- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L16360)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |
| `result`, `a`, `dec` | В mpdecimal `result` получает преобразованное число; `a`/`dec` задают исходное число. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | Строка или массив цифр, их длина/знак, выходной буфер и формат/основание преобразования. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L16182)
- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L16195)
- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L16196)
- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L16197)
- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L16198)
- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L16226)
- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L16230)
- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L16231)
- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L16232)
- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L16233)
- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L16234)
- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L16235)
- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L16240)
- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L16241)
- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L16321)
- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L16059)
- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L16364)
- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L16378)
- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L16379)
- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L16383)
- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L16384)
- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L16385)
- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L16386)
- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L16387)
- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L16388)
- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L16389)
- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L16390)
- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L16391)
- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L16392)
- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L16393)
- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L16394)
- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L16395)
- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L16396)
- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L16397)
- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L16398)
- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L16399)
- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L16401)
- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L16402)
- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L16435)
- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L16436)
- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L16459)
- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L16463)
- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L16495)
- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L16496)
- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L16500)
- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L16501)
- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L16502)
- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L16503)
- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L16504)
- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L16505)
- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L16506)
- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L16507)
- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L16508)
- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L16509)
- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L16548)
- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L16549)
- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L16551)
- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L16552)
- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L16553)
- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L16554)
- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L16555)
- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L16556)
- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L16557)
- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L16558)
- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L16559)
- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L16560)
- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L16561)
- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L16562)
- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L16563)
- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L16564)
- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L16565)
- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L16566)
- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L16567)
- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L16568)
- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L16575)
- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L16576)
- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L16577)
- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L16578)
- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L16579)
- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L16580)
- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L16600)
- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L16601)
- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L16604)
- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L16605)
- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L16606)
- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L16607)
- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L16608)
- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L16609)
- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L16610)
- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L16611)
- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L16612)
- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L16613)
- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L16614)
- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L16615)
- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L16616)
- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L16617)
- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L16618)
- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L16619)
- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L16620)
- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L16621)
- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L16622)
- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L16623)
- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L16624)
- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L16625)
- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L16626)
- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L16627)
- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L16636)
- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L16638)
- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L16639)
- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L16640)
- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L16641)
- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L16642)
- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L16643)
- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L16651)
- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L16652)
- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L16653)
- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L16654)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L16247)
- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L16260)
- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L16261)
- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L16262)
- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L16263)
- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L16264)
- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L16265)
- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16266)
- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L16267)
- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16303)
- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L16304)
- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L16306)
- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L16308)
- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L16309)
- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L16310)
- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L16311)
- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L16312)
- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L16313)
- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L16314)
- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L16315)
- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L16316)
- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L16317)
- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L16341)
- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L16342)
- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L16344)
- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L16345)
- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L16346)


<a id="family-decimal32"></a>
### Формат decimal32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L16322)
- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L16323)
- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L16324)
- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L16325)
- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L16326)
- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16327)
- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L16328)
- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L16330)
- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L16331)
- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L16332)
- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L16333)
- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L16334)
- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L16335)
- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L16336)
- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L16337)
- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L16348)
- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L16349)
- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L16351)
- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L16352)
- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L16353)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
