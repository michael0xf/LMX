# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L542) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L31) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L417) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L11788) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L20812) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `szLabel`, `nLabel` | Метка поля map: szLabel задаёт строковую метку, nLabel — целочисленную. Варианты FromMap/InMap/ToMap используют её вместо последовательного выбора поля. |
| `Bytes`, `dNum`, `fNum`, `nNum`, `uNum`, `b`, `Text`, `szString` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `uAmount` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement`, `uMajorType` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `containerEncoder` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L22614)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22615)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L22617)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22618)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L22621)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22622)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L22623)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22624)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L22626)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L22627)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L22629)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L22630)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22631)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L22634)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L22635)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L22636)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L22637)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22638)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L22640)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22641)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L22643)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22644)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22647)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22648)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L22649)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L22650)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L22653)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L22654)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22655)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L22656)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L22657)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22658)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L22660)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L22661)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22662)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L22665)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L22666)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22667)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L22668)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22669)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22670)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L22672)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L22673)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22674)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L22676)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L22677)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L22679)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L22680)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22681)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L22683)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22684)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L22686)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22687)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L22689)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L22690)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L22692)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22693)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22694)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L22696)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L22697)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22698)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22700)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22701)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22703)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22704)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22707)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22708)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22709)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22710)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L22712)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22713)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22715)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22716)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22718)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22719)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22721)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22722)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22724)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22725)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22728)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22729)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L22730)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22731)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L22733)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22734)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22736)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22737)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22739)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22740)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L22742)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22743)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L22745)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22746)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L22749)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22750)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22751)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L22753)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L22754)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22755)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L22757)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L22758)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L22760)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L22761)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22762)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L22764)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L22765)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22766)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L22768) — Закрыть открытый массив.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22769) — Закрыть открытый массив неопределённой длины.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22770)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L22771) — Закрыть обёртывающую строку байтов `bstr`.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L22772) — Завершить строку байтов, записанную непосредственно в кодируемые данные.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L22773) — Закрыть открытый словарь.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22774) — Закрыть открытый словарь неопределённой длины.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L22781) — Начать добавление элементов в массив.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L22782)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L22783)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22784)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22785) — Начать добавление элементов в массив неопределённой длины.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L22786)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L22787)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22788)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L22789) — Подготовить запись байтовой строки непосредственно в кодируемый вывод.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L22790)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22791)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L22792) — Начать добавление элементов в отображение.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L22793)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L22794)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22795)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22796) — Начать добавление элементов в отображение неопределённой длины.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L22797)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L22798)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22799)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22806)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22807)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22808)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22809)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L22923)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L22924)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L23096)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L23097)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L23098)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22619)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L22620)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L22628) — Добавить логическое значение.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22645)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L22646)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L22651) — Добавить число двойной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L22652) — Добавить число двойной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L22663) — Добавить число одинарной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L22664) — Добавить число одинарной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L22671) — Добавить 64-битное целое число со знаком в кодируемые данные.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L22682)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L22685)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22705) — Добавить большое число с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L22706) — Добавить большое число с плавающей точкой и мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22726) — Добавить десятичную дробь в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L22727) — Добавить десятичную дробь с мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L22735) — Добавить отрицательное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L22738) — Добавить положительное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L22752) — Добавить 64-битное беззнаковое целое число в кодируемые данные.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L22802)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L22803)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L22871) — Добавить `double` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L22872) — Добавить `float` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L22874) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L22875) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L22876) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L22886) — Вставить значение double в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L22887) — Вставить значение float в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L22889) — Вставить 16-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L22890) — Вставить 32-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L22891) — Вставить 64-битное целое число в UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L22906)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L22908)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L22909)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L22910)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L22911)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L22912)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L22913)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L22914)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L22921)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L23107)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L23108)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L23109)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L22613)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L22616)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22625)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L22632) — Добавить строку байтов в кодируемые данные.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L22633)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L22639)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L22642)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L22675)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L22678) — Добавить `NULL` в кодируемые данные.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L22691) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L22695) — Добавить простое значение.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L22699) — Добавить текст Base64 в кодируемые данные.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L22702) — Добавить данные base64url в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22711) — Добавить двоичный UUID в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L22714) — Добавить дату, отсчитываемую от эпохи.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L22717) — Добавить строку даты в формате RFC 3339.
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L22720) — Добавить дату как число дней от эпохи.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L22723) — Добавить строку даты без времени.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L22732) — Добавить данные в кодировке MIME в кодируемый вывод.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L22744) — Добавить текстовый URI в кодируемые данные.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L22747) — Добавить номер тега.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L22748) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L22756)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22763) — Начать кодирование CBOR, которое будет помещено в байтовую строку.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22767) — Отменить обёртывание в строку байтов.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L22780) — Проверить, равен ли NULL указатель на выходной буфер.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L22811) — Получить фрагмент закодированного CBOR для криптографического хеширования.
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L22869) — Добавить байт в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L22873) — Добавить строку с завершающим нулём в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L22884) — Вставить байт в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L22888) — Вставить строку с завершающим NUL в UsefulOutBuf.
- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L22904) — Закодировать двоичные данные в Base64.
- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23167) — Декодировать base16 в двоичные данные.
- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23169) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные.
- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23171) — Декодировать base64 или base64url с заполнением или без него в двоичные данные.
- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23173) — Закодировать двоичные данные в base16.
- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23175) — Закодировать двоичные данные в base32.
- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23177) — Закодировать двоичные данные в base64.
- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23618) — Декодировать base16 в двоичные данные и вернуть результат из пула.
- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23620) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23622) — Декодировать base64 или base64url с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23624) — Закодировать двоичные данные в base16 и вернуть результат из пула.
- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23626) — Закодировать двоичные данные в base32 и вернуть результат из пула.
- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23628) — Закодировать двоичные данные в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22907)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L22915)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L22917)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L22918)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L22919)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L22920)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L22922)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L22928)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L22944)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L23099)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L23100)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L23101)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L23102)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L23103)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L23104)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L23105)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L23106)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L23110)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L23111)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23112)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L23113)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L23114)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L23115)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23116)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L23117)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L23120)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L23121)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L22659) — Добавить байты, уже закодированные в CBOR.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L22688)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L22741) — Добавить регулярное выражение, совместимое с Perl.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L22759) — Добавить `undef` в кодируемые данные.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L22775) — Закодировать заголовок элемента данных CBOR.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L22776) — Получить результат кодирования.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L22777) — Получить размер закодированного CBOR и состояние ошибки.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L22778) — Получить состояние ошибки кодирования.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L22779)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L22800)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L22801)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L22804)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L22805)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L22810) — Получить буфер, переданный в QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L22812) — Получить текущую границу закодированных данных.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L22870) — Добавить байты в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22877) — Добавить `UsefulBuf` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L22878) — Проверить, добавлены ли данные в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L22885) — Вставить буфер данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22892) — Вставить байты в UsefulOutBuf.
- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L22903) — Закодировать текстовую строку в base64.
- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L22905) — Получить длину закодированной строки по длине исходной.
- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L23166) — Декодировать base16 в текст.
- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L23168) — Декодировать base32 или base32hex с заполнением или без него в текст.
- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L23170) — Декодировать base64 или base64url с заполнением или без него в текст.
- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L23172) — Закодировать текст в base16.
- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L23174) — Закодировать текст в base32.
- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L23176) — Закодировать текст в base64.
- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L23617) — Декодировать base16 и вернуть результат из пула.
- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L23619) — Декодировать base32 или base32hex с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L23621) — Декодировать base64 или base64url с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L23623) — Закодировать текст в base16 и вернуть результат из пула.
- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L23625) — Закодировать текст в base32 и вернуть результат из пула.
- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L23627) — Закодировать текст в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L22916)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L22925)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L22926)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L22927)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L22929)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L22930)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L23118)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L23119)

<a id="example-capi_4995926417c4fdcd"></a>
#### Пример: `document\binary\base64_encode_len`

Вычисление выходной ёмкости для кодирования трёх байтов в Base64.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\apr_util\prepared\base64_encode_len(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_len` | `3` — Длина входа в байтах без завершающего NUL исходной строки. |

Условия примера:

- Результат включает завершающий NUL: три байта дают четыре символа Base64 и один завершающий символ.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L63)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Пример: `document\binary\cbor_encoder_get_buffer_size`

Кодирование беззнакового целого 24 и измерение полученных двух байтов CBOR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\tinycbor\prepared\cbor_encoder_get_buffer_size(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_encoder` | `CborEncoder`, инициализированный с восьмибайтовым назначением и `flags = 0`, после успешного `cbor_encode_uint` для 24. |
| `arg_buffer` | Тот же указатель исходного буфера, который передавался в `cbor_encoder_init`. |

Условия примера:

- Перед запросом размера буфера проверьте, что `cbor_encode_uint` вернул `CborNoError`; переполнения назначения быть не должно.
- Буфер остаётся во владении вызывающего. Кодировщик и исходный указатель буфера должны относиться к одной живой области памяти.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L76)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
