# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6143)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6157)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6184)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6198)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6241)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6257)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6273)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6288)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6316)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6330)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6357)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6371)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6385)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6425)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6439)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6453)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6467)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6481)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6508)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6522)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6549)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6563)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6606)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6622)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6638)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6653)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6694)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6708)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6722)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6736)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6750)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6764)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6791)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6805)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6819)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6859)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6873)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6887)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6901)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6915)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6929)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6956)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6970)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6984)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7011)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7025)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7051)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7064)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7077)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7103)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7117)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7144)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7158)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7185)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7199)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7226)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7240)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7254)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7281)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7295)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7309)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7337)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7352)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7381)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7396)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7442)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7459)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7476)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7492)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7522)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7537)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7566)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7581)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7610)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7625)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7654)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7669)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7698)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7713)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7759)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7776)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7793)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7809)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7839)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7854)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7883)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7898)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7927)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7942)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7971)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7986)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8015)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8030)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8071)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8085)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8099)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8126)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8140)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8154)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8181)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8195)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8221)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8234)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8247)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8272)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8285)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8298)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8323) — Закрыть открытый массив.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8335) — Закрыть открытый массив неопределённой длины.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8347)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8360) — Закрыть обёртывающую строку байтов `bstr`.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8374) — Завершить строку байтов, записанную непосредственно в кодируемые данные.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8387) — Закрыть открытый словарь.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8399) — Закрыть открытый словарь неопределённой длины.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8489) — Начать добавление элементов в массив.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8501)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8514)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8527)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8540) — Начать добавление элементов в массив неопределённой длины.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8552)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8565)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8578)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8591) — Подготовить запись байтовой строки непосредственно в кодируемый вывод.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8604)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8618)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8632) — Начать добавление элементов в отображение.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8644)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8657)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8670)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8683) — Начать добавление элементов в отображение неопределённой длины.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8695)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8708)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8721)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8820)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8833)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8846)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8859)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1042)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1055)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2841)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2854)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2867)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6212)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6226)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6344) — Добавить логическое значение.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6577)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6591)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6668) — Добавить число двойной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6681) — Добавить число двойной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6833) — Добавить число одинарной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6846) — Добавить число одинарной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6943) — Добавить 64-битное целое число со знаком в кодируемые данные.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7090)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7131)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7411) — Добавить большое число с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7426) — Добавить большое число с плавающей точкой и мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7728) — Добавить десятичную дробь в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7743) — Добавить десятичную дробь с мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7869) — Добавить отрицательное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7913) — Добавить положительное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8113) — Добавить 64-битное беззнаковое целое число в кодируемые данные.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8765)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8778)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9589) — Добавить `double` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9602) — Добавить `float` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9628) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9641) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9654) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9783) — Вставить значение double в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9797) — Вставить значение float в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9825) — Вставить 16-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9839) — Вставить 32-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9853) — Вставить 64-битное целое число в UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L819)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L846)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L859)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L872)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L885)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L899)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L912)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L925)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1017)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2988)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3001)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3014)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6130)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6171)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6303)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6399) — Добавить строку байтов в кодируемые данные.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6412)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6495)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6536)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6998)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7039) — Добавить `NULL` в кодируемые данные.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7213) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7268) — Добавить простое значение.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7323) — Добавить текст Base64 в кодируемые данные.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7367) — Добавить данные base64url в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7508) — Добавить двоичный UUID в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7552) — Добавить дату, отсчитываемую от эпохи.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7596) — Добавить строку даты в формате RFC 3339.
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7640) — Добавить дату как число дней от эпохи.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7684) — Добавить строку даты без времени.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7825) — Добавить данные в кодировке MIME в кодируемый вывод.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8001) — Добавить текстовый URI в кодируемые данные.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8045) — Добавить номер тега.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8058) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8168)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8260) — Начать кодирование CBOR, которое будет помещено в байтовую строку.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8311) — Отменить обёртывание в строку байтов.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8477) — Проверить, равен ли NULL указатель на выходной буфер.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8884) — Получить фрагмент закодированного CBOR для криптографического хеширования.
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9562) — Добавить байт в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9615) — Добавить строку с завершающим нулём в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9754) — Вставить байт в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9811) — Вставить строку с завершающим NUL в UsefulOutBuf.
- [`document\binary\apr_base64_encode_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2896) — Закодировать двоичные данные в Base64.
- [`document\binary\apr_decode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5817) — Декодировать base16 в двоичные данные.
- [`document\binary\apr_decode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5849) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные.
- [`document\binary\apr_decode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5881) — Декодировать base64 или base64url с заполнением или без него в двоичные данные.
- [`document\binary\apr_encode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6060) — Закодировать двоичные данные в base16.
- [`document\binary\apr_encode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6092) — Закодировать двоичные данные в base32.
- [`document\binary\apr_encode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6124) — Закодировать двоичные данные в base64.
- [`document\binary\apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8417) — Декодировать base16 в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8449) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8481) — Декодировать base64 или base64url с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pencode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8513) — Закодировать двоичные данные в base16 и вернуть результат из пула.
- [`document\binary\apr_pencode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8545) — Закодировать двоичные данные в base32 и вернуть результат из пула.
- [`document\binary\apr_pencode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8577) — Закодировать двоичные данные в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L832)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L938)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L964)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L977)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L990)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1004)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1030)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1109)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1327)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2880)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2894)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2908)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2921)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2935)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2948)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2962)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2975)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3027)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3042)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3057)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3071)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3086)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3100)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3115)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3129)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3168)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3182)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6778) — Добавить байты, уже закодированные в CBOR.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7172)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7957) — Добавить регулярное выражение, совместимое с Perl.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8209) — Добавить `undef` в кодируемые данные.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8411) — Закодировать заголовок элемента данных CBOR.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8426) — Получить результат кодирования.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8439) — Получить размер закодированного CBOR и состояние ошибки.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8452) — Получить состояние ошибки кодирования.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8464)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8734)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8748)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8791)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8805)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8872) — Получить буфер, переданный в QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8897) — Получить текущую границу закодированных данных.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9575) — Добавить байты в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9667) — Добавить `UsefulBuf` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9680) — Проверить, добавлены ли данные в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9768) — Вставить буфер данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9867) — Вставить байты в UsefulOutBuf.
- [`document\binary\apr_base64_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2882) — Закодировать текстовую строку в base64.
- [`document\binary\apr_base64_encode_len`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2910) — Получить длину закодированной строки по длине исходной.
- [`document\binary\apr_decode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5801) — Декодировать base16 в текст.
- [`document\binary\apr_decode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5833) — Декодировать base32 или base32hex с заполнением или без него в текст.
- [`document\binary\apr_decode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5865) — Декодировать base64 или base64url с заполнением или без него в текст.
- [`document\binary\apr_encode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6044) — Закодировать текст в base16.
- [`document\binary\apr_encode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6076) — Закодировать текст в base32.
- [`document\binary\apr_encode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6108) — Закодировать текст в base64.
- [`document\binary\apr_pdecode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8401) — Декодировать base16 и вернуть результат из пула.
- [`document\binary\apr_pdecode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8433) — Декодировать base32 или base32hex с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\apr_pdecode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8465) — Декодировать base64 или base64url с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\apr_pencode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8497) — Закодировать текст в base16 и вернуть результат из пула.
- [`document\binary\apr_pencode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8529) — Закодировать текст в base32 и вернуть результат из пула.
- [`document\binary\apr_pencode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8561) — Закодировать текст в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L950)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1068)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1082)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1096)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1121)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1136)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3143)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3155)

<a id="example-capi_4995926417c4fdcd"></a>
#### Пример: `document\binary\apr_base64_encode_len`

Вычисление выходной ёмкости для кодирования трёх байтов в Base64.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr_util\capi_4995926417c4fdcd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_len` | `3` — Длина входа в байтах без завершающего NUL исходной строки. |

Условия примера:

- Результат включает завершающий NUL: три байта дают четыре символа Base64 и один завершающий символ.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L62)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Пример: `document\binary\cbor_encoder_get_buffer_size`

Кодирование беззнакового целого 24 и измерение полученных двух байтов CBOR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_tinycbor\capi_b4614a8ac8da2f6c(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L75)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
