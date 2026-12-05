# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L479) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3146) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L366) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L10507) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L18650) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `szLabel`, `nLabel` | Метка поля map: szLabel задаёт строковую метку, nLabel — целочисленную. Варианты FromMap/InMap/ToMap используют её вместо последовательного выбора поля. |
| `pItem`, `pnValue`, `puValue`, `pdValue`, `pItemList`, `pValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR`, `pDateString`, `MantissaBuffer`, `pBstr`, `pMantissa`, `pBytes`, `pText`, `pString` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `uConvertTypes`, `max_count`, `count`, `min_count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L14204) — Войти в массив для декодирования в режиме с ограничением границ.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10888)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14638)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13655) — Декодировать CBOR внутри строки байтов.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11698)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12933)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L14209) — Войти в словарь для декодирования и поиска.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10821)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14382)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13998) — Выйти из ранее открытого для декодирования массива.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14003) — Выйти из ранее открытого CBOR, обёрнутого в строку байтов.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14008) — Выйти из ранее открытого для декодирования словаря.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11315)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14487)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11680)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12915)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L11685)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12920)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L11606)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12794)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L11842)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12732)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L11828)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12718)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L11755)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12990)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L11229)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14528)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11193)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14474)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11711)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12946)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11716)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12951)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L11622)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12799)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L11847)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12746)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11334)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12544)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11339)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12549)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L11241)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14540)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L11781)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13016)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L11768)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13003)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11352)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12562)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11357)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12567)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11253)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14552)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L11667) — Получить элемент словаря по метке и типу.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12902)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L14220) — Получить несколько помеченных элементов словаря CBOR.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L12421) — Получить сразу группу помеченных элементов словаря с помощью callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L11814)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12704)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11320)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14492)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L10826)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14387)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L11729)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12964)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L11265)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14564)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11217)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14516)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11370)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12580)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11375)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12585)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11277)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14576)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L11742)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12977)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L10831)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14392)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13761)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13417)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11390)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12502)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11404)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12516)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11180)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12435)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11418)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12530)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1324)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1334)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L5740) — Прочитать начало массива и вернуть число элементов.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4940)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L5010) — Прочитать начало массива точно заданного размера.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L5036) — Прочитать начало массива не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5129) — Прочитать nil или начало массива не более чем из max_count элементов; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5922) — Прочитать nil или начало массива; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L5147) — Прочитать начало массива с числом элементов в заданном диапазоне и вернуть их число.

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13801) — Декодировать следующий элемент как большое число с плавающей точкой.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L13620) — Декодировать следующий элемент как большое число с плавающей точкой и мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L13788) — Декодировать следующий элемент как число произвольной точности.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L14316) — Декодировать следующий элемент как логическое значение.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13806) — Декодировать следующий элемент как десятичную дробь.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L13625) — Декодировать следующий элемент как десятичную дробь с мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14294) — Декодировать следующий элемент как число двойной точности.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L13213) — Декодировать следующий элемент как число двойной точности с базовым преобразованием.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13218) — Декодировать следующий элемент как число двойной точности с преобразованием.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L14327) — Декодировать следующий элемент как 64-битное целое число со знаком.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13230) — Декодировать следующий элемент как 64-битное целое число со знаком с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13235) — Декодировать следующий элемент как 64-битное целое число со знаком с преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L14360) — Декодировать следующий элемент как 64-битное беззнаковое целое число.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13247) — Декодировать следующий элемент как 64-битное беззнаковое целое число с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13252) — Декодировать следующий элемент как 64-битное беззнаковое целое число с преобразованиями.
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L13266)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13279)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13292)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L10536)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L10541) — Безопасно преобразовать `int64_t` в целочисленные типы меньшего размера.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L10546)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L10551)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L10556)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L10561)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L10566)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14663) — Прочитать `double` из входного буфера.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14673) — Прочитать `float` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14678) — Прочитать `uint16_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14683) — Прочитать `uint32_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14688) — Прочитать `uint64_t` из входного буфера.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L19279)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L19284)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L19289)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L19294)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L19299)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L19304)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L19309)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L19314)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L19319)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L19324)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L19339)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1109)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1114)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1171)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1176)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1214)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1225)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1181)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1298)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1230)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1251)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1140)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1308)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1235)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1256)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1150)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1240)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1468)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L5750)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L5755) — Прочитать число и вернуть double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3613) — Прочитать число с проверкой заданного диапазона и вернуть double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5760)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L5770) — Прочитать число и вернуть float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3649) — Прочитать число с проверкой заданного диапазона и вернуть float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5775)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13708) — Декодировать следующий элемент как UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L14139) — Декодировать следующий элемент как строку байтов.
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L13667) — Декодировать следующий элемент как строку даты.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L13672) — Декодировать следующий элемент как строку даты без времени.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L13732) — Декодировать следующий элемент как дату, отсчитываемую от эпохи.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L13720) — Декодировать следующий элемент как число дней от эпохи.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L13775) — Декодировать следующий элемент как сообщение MIME.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L14150) — Обойти дерево от родителя к потомкам, как QCBORDecode_VGetNext(), без внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L14182)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L12487) — Получить номера тегов элемента.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13189) — Получить номера тегов последнего декодированного элемента.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14028) — Декодировать следующий элемент как `null`.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L14349) — Декодировать следующий элемент как простое значение CBOR.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L14283) — Декодировать следующий элемент как текстовую строку.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L13696) — Декодировать следующий элемент как URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14033) — Декодировать следующий элемент как значение CBOR `undefined`.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L12598)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L14155) — Посмотреть следующий элемент без его потребления и без использования внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13873)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L12102)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L14259)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L14160)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L14165) — Получить следующий элемент, полностью прочитав его, если это словарь или массив.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L14170) — Посмотреть следующий элемент без его потребления.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14658) — Прочитать байт из входного буфера.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13090) — Получить указатель на байты входного буфера.
- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L417) — Декодировать Base64 в двоичные данные.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L19226)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L18982)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L19329)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L19242)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L19268)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L19334)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L19231)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1198)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1329)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1442)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1447)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1414)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1452)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1419)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1457)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1424)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1429)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1382)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1387)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1350)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1355)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1392)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1360)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1397)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1365)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1402)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1370)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L1073)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1203)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1339)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L5720) — Завершить чтение двоичного блока.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L5725) — Завершить чтение двоичного блока расширенного типа.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L5735) — Завершить чтение строки.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L5745) — Прочитать начало двоичного блока и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4886) — Прочитать двоичный блок с ограничением максимального размера, выделив память для данных.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4406) — Прочитать двоичный блок в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L5063) — Прочитать начало двоичного блока и проверить, что размер не превышает заданного числа байтов.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5015) — Прочитать начало двоичного блока и проверить точное совпадение размера с заданным числом байтов.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4654) — Прочитать двоичный блок точно заданного размера в указанный буфер.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4411) — Прочитать строку в указанный буфер, проверить отсутствие NUL внутри и добавить завершающий NUL.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4786) — Выделить память и прочитать строку без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L5938) — Прочитать строку и проверить точное совпадение с заданной строкой с завершающим NUL.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L5976) — Прочитать начало объекта расширенного типа, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4594) — Прочитать данные расширенного типа с ограничением размера, выделить память и записать тип в type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4352) — Прочитать данные расширенного типа в буфер, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4678) — Прочитать начало объекта расширенного типа, проверить ограничение размера в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4666) — Прочитать начало объекта расширенного типа, проверить точный размер в байтах и записать тип в type.

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Пример: `document\binary\QCBORDecode_GetNthTag`

Декодирование CBOR D9 03 E8 01 и получение тега 1000 целочисленного элемента 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\qcbor\prepared\QCBORDecode_GetNthTag(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_pCtx` | Живой `QCBORDecodeContext`, инициализированный для обычного декодирования байтов `0xd9,0x03,0xe8,0x01`, после одного успешного `QCBORDecode_GetNext`. |
| `arg_pItem` | Успешно декодированный `QCBORItem` с целым значением 1 и ещё не обработанным тегом. |
| `arg_uIndex` | `0` — Индекс самого внутреннего сохранённого тега. |

Условия примера:

- Поддержка тегов должна быть включена; проверка собирается без `QCBOR_DISABLE_TAGS`.
- Сохраняйте пару из контекста декодирования и декодированного элемента: большие значения тегов могут разрешаться через состояние, принадлежащее контексту.
- Пример владеет контекстом, элементом и закодированными байтами. После проверки завершите декодирование и освободите настроенный allocator строк.

В проверке примера ожидается: `1000`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L71)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pItem`, `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13993) — Проверить, находится ли курсор в конце входных данных.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L14018) — Получить и сбросить ошибку декодирования.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L14232) — Получить закодированные байты массива.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L13638) — Декодировать следующий элемент как текст base64.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L13643) — Декодировать следующий элемент как текст base64URL.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L14023) — Получить ошибку декодирования.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L14237) — Получить байты, составляющие словарь.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L13684) — Декодировать следующий элемент как регулярное выражение.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L12089) — Инициализировать контекст декодера CBOR.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L13972) — Проверить, означает ли ошибка некорректную структуру CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L13977) — Проверить, допускает ли ошибка декодирования восстановление.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L13819)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L14272)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14038) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14043) — Переместить курсор обхода в начало отображения, массива, CBOR в байтовой строке или входных данных.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L11992) — Вручную установить состояние ошибки или пользовательскую ошибку.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L12049) — Настроить MemPool для выделения памяти под строки неопределённой длины.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L11861) — Задать пользовательское средство выделения памяти для строк неопределённой длины.
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14048) — Получить текущее смещение курсора обхода во входном CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14653) — Получить длину входного буфера.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14668) — Получить состояние ошибки.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13095) — Прочитать `UsefulBuf` из входного буфера.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14693) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14724) — Получить позицию конца данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14729) — Получить текущее состояние ошибки.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14734) — Получить указатель и длину неиспользованной части выходного буфера.
- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L412) — Декодировать строку в обычный текст.
- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L401) — Получить максимальную длину буфера для декодирования заданной строки в обычный текст.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L19043)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L19258)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L19263)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L19095)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1125)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1186)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1130)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1267)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1135)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1145)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1303)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1155)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1160)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1473)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1313)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L5710) — Прочитать и отбросить следующий объект.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L5715) — Завершить чтение массива.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L5730) — Завершить чтение словаря.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4163) — Завершить чтение заданного типа.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L4114) — Прочитать строку из заданного списка и вернуть её индекс.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L4119) — Прочитать строку из заданного списка и вернуть её индекс; при отсутствии совпадения вернуть `count`.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L5765) — Прочитать логическое значение; если оно не false, установить mpack_error_type.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L5780) — Прочитать 16-битное знаковое целое.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3672) — Прочитать 16-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3696) — Прочитать 16-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L5785) — Прочитать 32-битное знаковое целое.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3719) — Прочитать 32-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3743) — Прочитать 32-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L5790) — Прочитать 64-битное знаковое целое.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3766) — Прочитать 64-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3817) — Прочитать 64-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L5795) — Прочитать 8-битное знаковое целое.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3853) — Прочитать 8-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3882) — Прочитать 8-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14013) — Проверить успешное завершение декодирования.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L14338) — Получить число уже прочитанных байтов.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
