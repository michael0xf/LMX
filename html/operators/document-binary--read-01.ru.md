# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L542) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3549) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L417) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L11788) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L20812) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L22461) — Войти в массив для декодирования в режиме с ограничением границ.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22462)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22463)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L22464) — Декодировать CBOR внутри строки байтов.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22465)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22466)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L22467) — Войти в словарь для декодирования и поиска.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22468)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22469)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L22470) — Выйти из ранее открытого для декодирования массива.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L22471) — Выйти из ранее открытого CBOR, обёрнутого в строку байтов.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L22472) — Выйти из ранее открытого для декодирования словаря.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22476)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22477)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22479)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22480)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L22482)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22483)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L22486)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22487)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L22488)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22489)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L22491)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22492)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L22494)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22495)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L22497)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22498)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22500)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22501)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22503)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22504)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22506)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22507)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L22510)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22511)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L22512)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22513)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22517)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22518)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22519)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22520)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L22521)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22522)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L22524)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22525)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L22527)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22528)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22533)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22534)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22535)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22536)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22537)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22538)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L22539) — Получить элемент словаря по метке и типу.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22540)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L22541) — Получить несколько помеченных элементов словаря CBOR.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L22542) — Получить сразу группу помеченных элементов словаря с помощью callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L22544)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22545)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22547)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22548)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L22554)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22555)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L22557)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22558)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L22560)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22561)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22563)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22564)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22568)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22569)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22570)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22571)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22572)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22573)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L22575)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22576)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L22578)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22579)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22586)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22587)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22590)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22591)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22593)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22594)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22597)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22598)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22600)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22601)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L23037)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L23067)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L23195) — Прочитать начало массива и вернуть число элементов.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L23196)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L23197) — Прочитать начало массива точно заданного размера.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L23198) — Прочитать начало массива не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23199) — Прочитать nil или начало массива не более чем из max_count элементов; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23200) — Прочитать nil или начало массива; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L23201) — Прочитать начало массива с числом элементов в заданном диапазоне и вернуть их число.

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22484) — Декодировать следующий элемент как большое число с плавающей точкой.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L22485) — Декодировать следующий элемент как большое число с плавающей точкой и мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L22490) — Декодировать следующий элемент как число произвольной точности.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L22496) — Декодировать следующий элемент как логическое значение.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22508) — Декодировать следующий элемент как десятичную дробь.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L22509) — Декодировать следующий элемент как десятичную дробь с мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L22514) — Декодировать следующий элемент как число двойной точности.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L22515) — Декодировать следующий элемент как число двойной точности с базовым преобразованием.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22516) — Декодировать следующий элемент как число двойной точности с преобразованием.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L22530) — Декодировать следующий элемент как 64-битное целое число со знаком.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22531) — Декодировать следующий элемент как 64-битное целое число со знаком с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22532) — Декодировать следующий элемент как 64-битное целое число со знаком с преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L22565) — Декодировать следующий элемент как 64-битное беззнаковое целое число.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22566) — Декодировать следующий элемент как 64-битное беззнаковое целое число с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22567) — Декодировать следующий элемент как 64-битное беззнаковое целое число с преобразованиями.
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L22589)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22592)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22599)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L22813)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L22814) — Безопасно преобразовать `int64_t` в целочисленные типы меньшего размера.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L22815)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L22816)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L22817)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L22818)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L22819)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L22854) — Прочитать `double` из входного буфера.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L22856) — Прочитать `float` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L22857) — Прочитать `uint16_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L22858) — Прочитать `uint32_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L22859) — Прочитать `uint64_t` из входного буфера.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L22946)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L22948)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L22949)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L22950)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L22951)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L22952)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L22953)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L22954)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L22955)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L22958)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L22965)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L23040)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L23041)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L23043)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L23044)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L23063)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L23064)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L23065)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L23072)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L23073)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L23074)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L23075)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L23080)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L23081)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L23082)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L23083)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L23086)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23087)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L23208)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L23212) — Прочитать число и вернуть double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L23213) — Прочитать число с проверкой заданного диапазона и вернуть double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L23214)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L23223) — Прочитать число и вернуть float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L23224) — Прочитать число с проверкой заданного диапазона и вернуть float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L23225)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22493) — Декодировать следующий элемент как UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L22499) — Декодировать следующий элемент как строку байтов.
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L22502) — Декодировать следующий элемент как строку даты.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L22505) — Декодировать следующий элемент как строку даты без времени.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L22523) — Декодировать следующий элемент как дату, отсчитываемую от эпохи.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L22526) — Декодировать следующий элемент как число дней от эпохи.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L22543) — Декодировать следующий элемент как сообщение MIME.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L22549) — Обойти дерево от родителя к потомкам, как QCBORDecode_VGetNext(), без внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L22550)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L22551) — Получить номера тегов элемента.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L22552) — Получить номера тегов последнего декодированного элемента.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L22553) — Декодировать следующий элемент как `null`.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L22559) — Декодировать следующий элемент как простое значение CBOR.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L22562) — Декодировать следующий элемент как текстовую строку.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L22574) — Декодировать следующий элемент как URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L22577) — Декодировать следующий элемент как значение CBOR `undefined`.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L22582)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L22585) — Посмотреть следующий элемент без его потребления и без использования внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L22595)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L22596)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L22605)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L22610)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L22611) — Получить следующий элемент, полностью прочитав его, если это словарь или массив.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L22612) — Посмотреть следующий элемент без его потребления.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L22852) — Прочитать байт из входного буфера.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L22853) — Получить указатель на байты входного буфера.
- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L22901) — Декодировать Base64 в двоичные данные.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L22947)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L22957)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L22959)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L22960)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L22961)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L22962)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L22963)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L23038)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23039)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L23045)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L23046)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23047)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L23048)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L23049)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L23050)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23051)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L23052)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L23053)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L23054)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23055)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L23056)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L23057)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L23058)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L23059)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L23060)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L23061)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23062)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L23069)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L23078)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L23079)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L23189) — Завершить чтение двоичного блока.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L23190) — Завершить чтение двоичного блока расширенного типа.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L23192) — Завершить чтение строки.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L23202) — Прочитать начало двоичного блока и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L23203) — Прочитать двоичный блок с ограничением максимального размера, выделив память для данных.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L23204) — Прочитать двоичный блок в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L23205) — Прочитать начало двоичного блока и проверить, что размер не превышает заданного числа байтов.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23206) — Прочитать начало двоичного блока и проверить точное совпадение размера с заданным числом байтов.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L23207) — Прочитать двоичный блок точно заданного размера в указанный буфер.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L23209) — Прочитать строку в указанный буфер, проверить отсутствие NUL внутри и добавить завершающий NUL.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23210) — Выделить память и прочитать строку без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L23211) — Прочитать строку и проверить точное совпадение с заданной строкой с завершающим NUL.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L23217) — Прочитать начало объекта расширенного типа, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L23218) — Прочитать данные расширенного типа с ограничением размера, выделить память и записать тип в type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L23219) — Прочитать данные расширенного типа в буфер, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L23220) — Прочитать начало объекта расширенного типа, проверить ограничение размера в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L23221) — Прочитать начало объекта расширенного типа, проверить точный размер в байтах и записать тип в type.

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

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L22460) — Проверить, находится ли курсор в конце входных данных.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L22474) — Получить и сбросить ошибку декодирования.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L22475) — Получить закодированные байты массива.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L22478) — Декодировать следующий элемент как текст base64.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L22481) — Декодировать следующий элемент как текст base64URL.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L22529) — Получить ошибку декодирования.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L22546) — Получить байты, составляющие словарь.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L22556) — Декодировать следующий элемент как регулярное выражение.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L22580) — Инициализировать контекст декодера CBOR.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L22581) — Проверить, означает ли ошибка некорректную структуру CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L22583) — Проверить, допускает ли ошибка декодирования восстановление.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L22588)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L22602)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L22603) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L22604) — Переместить курсор обхода в начало отображения, массива, CBOR в байтовой строке или входных данных.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L22606) — Вручную установить состояние ошибки или пользовательскую ошибку.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L22607) — Настроить MemPool для выделения памяти под строки неопределённой длины.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L22608) — Задать пользовательское средство выделения памяти для строк неопределённой длины.
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L22609) — Получить текущее смещение курсора обхода во входном CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L22851) — Получить длину входного буфера.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L22855) — Получить состояние ошибки.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22860) — Прочитать `UsefulBuf` из входного буфера.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L22864) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L22880) — Получить позицию конца данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L22881) — Получить текущее состояние ошибки.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L22882) — Получить указатель и длину неиспользованной части выходного буфера.
- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L22900) — Декодировать строку в обычный текст.
- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L22902) — Получить максимальную длину буфера для декодирования заданной строки в обычный текст.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L22933)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L22945)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L22956)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L22964)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L23042)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L23066)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L23068)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L23070)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L23071)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L23076)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L23077)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L23084)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L23085)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L23088)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L23089)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L23187) — Прочитать и отбросить следующий объект.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L23188) — Завершить чтение массива.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L23191) — Завершить чтение словаря.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L23193) — Завершить чтение заданного типа.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L23215) — Прочитать строку из заданного списка и вернуть её индекс.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L23216) — Прочитать строку из заданного списка и вернуть её индекс; при отсутствии совпадения вернуть `count`.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L23222) — Прочитать логическое значение; если оно не false, установить mpack_error_type.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L23226) — Прочитать 16-битное знаковое целое.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L23227) — Прочитать 16-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L23228) — Прочитать 16-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L23229) — Прочитать 32-битное знаковое целое.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L23230) — Прочитать 32-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L23231) — Прочитать 32-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L23232) — Прочитать 64-битное знаковое целое.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L23233) — Прочитать 64-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L23234) — Прочитать 64-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L23235) — Прочитать 8-битное знаковое целое.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L23236) — Прочитать 8-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L23237) — Прочитать 8-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L22473) — Проверить успешное завершение декодирования.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L22584) — Получить число уже прочитанных байтов.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
