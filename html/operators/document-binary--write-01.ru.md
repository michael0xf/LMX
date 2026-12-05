# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L479) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L28) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L366) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L10507) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L18650) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L12259)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11033)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L12264)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11038)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L12407)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11166)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L12246)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L11020)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L12293)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L11067)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L12128)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L10901)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12133)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L12298)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L11072)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L12303)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L11077)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12308)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L12202)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L10957)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L14588)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11289)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11152)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12393)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L12233)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L11007)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L12146)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L10914)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12151)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L12156)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L10919)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12161)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L12320)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L11089)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12325)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L12174)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L10944)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12179)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L12184)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L10932)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12189)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12214)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L10969)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12219)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L12337)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L11101)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L14397)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L10836)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14402)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L12276)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11050)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L12281)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11055)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L12349)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L11113)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L14600)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11301)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14605)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L12628)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L11444)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12633)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11514)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12813)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11519)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12818)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11653)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12777)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L11500)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12689)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L11550)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12849)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L11458)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12647)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11794)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13029)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L11471)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12660)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11799)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13034)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11638)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12762)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L11486)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12675)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L11563)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12862)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11532)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12831)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11537)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12836)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L11576)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12875)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L11589)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12888)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L12361)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11125)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12366)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12610)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L11431)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12615)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L12378)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L11137)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L14407)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L10841)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14412)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L14417)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L10846)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14422)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14073) — Закрыть открытый массив.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14078) — Закрыть открытый массив неопределённой длины.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14305)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L10694) — Закрыть обёртывающую строку байтов `bstr`.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13046) — Завершить строку байтов, записанную непосредственно в кодируемые данные.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14083) — Закрыть открытый словарь.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14088) — Закрыть открытый словарь неопределённой длины.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14103) — Начать добавление элементов в массив.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L14427)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L10851)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14432)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14108) — Начать добавление элементов в массив неопределённой длины.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L14437)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L10856)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14442)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L14248) — Подготовить запись байтовой строки непосредственно в кодируемый вывод.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L11205)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14504)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14113) — Начать добавление элементов в отображение.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L14447)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L10861)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14452)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14118) — Начать добавление элементов в отображение неопределённой длины.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L14457)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L10866)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14462)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13380)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13385)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13390)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13395)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L19070)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L19075)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L920)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L882)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L925)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L10993)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L12076)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L10681) — Добавить логическое значение.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L10981)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L12063)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L10706) — Добавить число двойной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L10711) — Добавить число двойной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L10758) — Добавить число одинарной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L10763) — Добавить число одинарной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L10877) — Добавить 64-битное целое число со знаком в кодируемые данные.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11889)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11894)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13480) — Добавить большое число с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13604) — Добавить большое число с плавающей точкой и мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13467) — Добавить десятичную дробь в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13590) — Добавить десятичную дробь с мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13522) — Добавить отрицательное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13527) — Добавить положительное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13317) — Добавить 64-битное беззнаковое целое число в кодируемые данные.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L10722)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L10774)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L10733) — Добавить `double` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L10785) — Добавить `float` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13164) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13200) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13339) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L10746) — Вставить значение double в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L10798) — Вставить значение float в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13177) — Вставить 16-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13305) — Вставить 32-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13368) — Вставить 64-битное целое число в UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L18671)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L18683)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L18695)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L18700)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L18738)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L18957)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L18712)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L18858)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L18880)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L486)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L498)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L503)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11873)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11878)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11905)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11910) — Добавить строку байтов в кодируемые данные.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11915)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L10810)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L14371)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11937)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14053) — Добавить `NULL` в кодируемые данные.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L14616) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L13406) — Добавить простое значение.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13505) — Добавить текст Base64 в кодируемые данные.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13510) — Добавить данные base64url в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13539) — Добавить двоичный UUID в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13441) — Добавить дату, отсчитываемую от эпохи.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13744) — Добавить строку даты в формате RFC 3339.
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13453) — Добавить дату как число дней от эпохи.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13749) — Добавить строку даты без времени.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13551) — Добавить данные в кодировке MIME в кодируемый вывод.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13575) — Добавить текстовый URI в кодируемые данные.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13328) — Добавить номер тега.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11970) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11981)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14063) — Начать кодирование CBOR, которое будет помещено в байтовую строку.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14068) — Отменить обёртывание в строку байтов.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14098) — Проверить, равен ли NULL указатель на выходной буфер.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L13057) — Получить фрагмент закодированного CBOR для криптографического хеширования.
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13428) — Добавить байт в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L14770) — Добавить строку с завершающим нулём в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13832) — Вставить байт в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L12460) — Вставить строку с завершающим NUL в UsefulOutBuf.
- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L390) — Закодировать двоичные данные в Base64.
- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L43) — Декодировать base16 в двоичные данные.
- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L53) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные.
- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L63) — Декодировать base64 или base64url с заполнением или без него в двоичные данные.
- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L73) — Закодировать двоичные данные в base16.
- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L83) — Закодировать двоичные данные в base32.
- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L93) — Закодировать двоичные данные в base64.
- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L112) — Декодировать base16 в двоичные данные и вернуть результат из пула.
- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L122) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L132) — Декодировать base64 или base64url с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L142) — Закодировать двоичные данные в base16 и вернуть результат из пула.
- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L152) — Закодировать двоичные данные в base32 и вернуть результат из пула.
- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L162) — Закодировать двоичные данные в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L18776)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L18914)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L18892)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L18869)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L18781)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L18946)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L18919)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L18924)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L19090)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L804)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L786)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L887)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L809)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L930)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L849)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L1027)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L935)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L707)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L675)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L661)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L712)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L688)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L739)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L725)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L693)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L628)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L633)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11926) — Добавить байты, уже закодированные в CBOR.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11948)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13563) — Добавить регулярное выражение, совместимое с Perl.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14058) — Добавить `undef` в кодируемые данные.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L10669) — Закодировать заголовок элемента данных CBOR.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14193) — Получить результат кодирования.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L14627) — Получить размер закодированного CBOR и состояние ошибки.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14093) — Получить состояние ошибки кодирования.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11959)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13493)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13355)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L13845)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L13859)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14123) — Получить буфер, переданный в QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14128) — Получить текущую границу закодированных данных.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L12448) — Добавить байты в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L12025) — Добавить `UsefulBuf` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14719) — Проверить, добавлены ли данные в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L12474) — Вставить буфер данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L12115) — Вставить байты в UsefulOutBuf.
- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L385) — Закодировать текстовую строку в base64.
- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L372) — Получить длину закодированной строки по длине исходной.
- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L38) — Декодировать base16 в текст.
- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L48) — Декодировать base32 или base32hex с заполнением или без него в текст.
- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L58) — Декодировать base64 или base64url с заполнением или без него в текст.
- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L68) — Закодировать текст в base16.
- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L78) — Закодировать текст в base32.
- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L88) — Закодировать текст в base64.
- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L107) — Декодировать base16 и вернуть результат из пула.
- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L117) — Декодировать base32 или base32hex с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127) — Декодировать base64 или base64url с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L137) — Закодировать текст в base16 и вернуть результат из пула.
- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L147) — Закодировать текст в base32 и вернуть результат из пула.
- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L157) — Закодировать текст в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L18764)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L18793)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L18805)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L18935)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L18819)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L18725)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L1088)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L1032)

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
