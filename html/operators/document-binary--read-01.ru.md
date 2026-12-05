# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3954) — Войти в массив для декодирования в режиме с ограничением границ.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3967)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3980)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3993) — Декодировать CBOR внутри строки байтов.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4007)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4022)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4037) — Войти в словарь для декодирования и поиска.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4050)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4063)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4076) — Выйти из ранее открытого для декодирования массива.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4088) — Выйти из ранее открытого CBOR, обёрнутого в строку байтов.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4100) — Выйти из ранее открытого для декодирования словаря.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4150)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4165)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4194)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4209)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4238)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4253)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4300)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4318)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4336)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4352)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4383)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4399)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4429)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4444)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4472)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4486)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4513)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4527)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4555)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4570)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4599)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4614)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4661)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4679)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4697)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4713)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4770)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4785)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4800)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4815)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4830)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4844)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4872)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4887)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4916)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4931)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4999)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5014)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5029)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5044)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5059)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5073)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5087) — Получить элемент словаря по метке и типу.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5102)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5117) — Получить несколько помеченных элементов словаря CBOR.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5130) — Получить сразу группу помеченных элементов словаря с помощью callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5160)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5176)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5206)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5221)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5302)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5315)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5342)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5357)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5385)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5399)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5426)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5440)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5495)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5510)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5525)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5540)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5555)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5569)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5597)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5612)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5639)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5652)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5743)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5757)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5800)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5816)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5847)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5863)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5908)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5923)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5953)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5969)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2059)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2467)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3815) — Прочитать начало массива и вернуть число элементов.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3827)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3843) — Прочитать начало массива точно заданного размера.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3856) — Прочитать начало массива не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3869) — Прочитать nil или начало массива не более чем из max_count элементов; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3883) — Прочитать nil или начало массива; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3896) — Прочитать начало массива с числом элементов в заданном диапазоне и вернуть их число.

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4268) — Декодировать следующий элемент как большое число с плавающей точкой.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4283) — Декодировать следующий элемент как большое число с плавающей точкой и мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4368) — Декодировать следующий элемент как число произвольной точности.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4459) — Декодировать следующий элемент как логическое значение.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4629) — Декодировать следующий элемент как десятичную дробь.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4644) — Декодировать следующий элемент как десятичную дробь с мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4729) — Декодировать следующий элемент как число двойной точности.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4742) — Декодировать следующий элемент как число двойной точности с базовым преобразованием.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4756) — Декодировать следующий элемент как число двойной точности с преобразованием.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4958) — Декодировать следующий элемент как 64-битное целое число со знаком.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4971) — Декодировать следующий элемент как 64-битное целое число со знаком с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4985) — Декодировать следующий элемент как 64-битное целое число со знаком с преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5454) — Декодировать следующий элемент как 64-битное беззнаковое целое число.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5467) — Декодировать следующий элемент как 64-битное беззнаковое целое число с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5481) — Декодировать следующий элемент как 64-битное беззнаковое целое число с преобразованиями.
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5785)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5832)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5938)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8909)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8922) — Безопасно преобразовать `int64_t` в целочисленные типы меньшего размера.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8935)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8948)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8961)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8974)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8987)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9375) — Прочитать `double` из входного буфера.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9399) — Прочитать `float` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9411) — Прочитать `uint16_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9423) — Прочитать `uint32_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9435) — Прочитать `uint64_t` из входного буфера.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1352)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1380)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1393)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1406)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1419)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1432)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1445)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1458)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1471)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1509)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1601)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2099)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2112)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2138)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2151)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2415)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2428)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2441)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2531)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2544)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2557)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2570)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2636)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2649)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2662)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2675)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2714)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2727)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3990)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4042) — Прочитать число и вернуть double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4054) — Прочитать число с проверкой заданного диапазона и вернуть double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4068)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4191) — Прочитать число и вернуть float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4203) — Прочитать число с проверкой заданного диапазона и вернуть float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4217)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4415) — Декодировать следующий элемент как UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4500) — Декодировать следующий элемент как строку байтов.
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4541) — Декодировать следующий элемент как строку даты.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4585) — Декодировать следующий элемент как строку даты без времени.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4858) — Декодировать следующий элемент как дату, отсчитываемую от эпохи.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4902) — Декодировать следующий элемент как число дней от эпохи.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5145) — Декодировать следующий элемент как сообщение MIME.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5236) — Обойти дерево от родителя к потомкам, как QCBORDecode_VGetNext(), без внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5249)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5263) — Получить номера тегов элемента.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5277) — Получить номера тегов последнего декодированного элемента.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5290) — Декодировать следующий элемент как `null`.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5372) — Декодировать следующий элемент как простое значение CBOR.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5413) — Декодировать следующий элемент как текстовую строку.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5583) — Декодировать следующий элемент как URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5627) — Декодировать следующий элемент как значение CBOR `undefined`.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5691)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5730) — Посмотреть следующий элемент без его потребления и без использования внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5879)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5894)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6024)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6091)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6104) — Получить следующий элемент, полностью прочитав его, если это словарь или массив.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6117) — Посмотреть следующий элемент без его потребления.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9350) — Прочитать байт из входного буфера.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9362) — Получить указатель на байты входного буфера.
- [`document\binary\apr_base64_decode_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2857) — Декодировать Base64 в двоичные данные.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1365)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1497)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1522)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1535)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1548)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1561)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1574)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2072)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2086)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2164)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2179)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2194)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2208)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2223)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2237)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2252)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2266)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2280)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2294)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2308)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2321)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2334)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2348)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2361)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2375)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2388)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2402)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2493)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2609)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2623)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3742) — Завершить чтение двоичного блока.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3754) — Завершить чтение двоичного блока расширенного типа.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3778) — Завершить чтение строки.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3910) — Прочитать начало двоичного блока и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3922) — Прочитать двоичный блок с ограничением максимального размера, выделив память для данных.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3936) — Прочитать двоичный блок в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3950) — Прочитать начало двоичного блока и проверить, что размер не превышает заданного числа байтов.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3963) — Прочитать начало двоичного блока и проверить точное совпадение размера с заданным числом байтов.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3976) — Прочитать двоичный блок точно заданного размера в указанный буфер.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4002) — Прочитать строку в указанный буфер, проверить отсутствие NUL внутри и добавить завершающий NUL.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4016) — Выделить память и прочитать строку без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4029) — Прочитать строку и проверить точное совпадение с заданной строкой с завершающим NUL.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4108) — Прочитать начало объекта расширенного типа, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4121) — Прочитать данные расширенного типа с ограничением размера, выделить память и записать тип в type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4136) — Прочитать данные расширенного типа в буфер, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4151) — Прочитать начало объекта расширенного типа, проверить ограничение размера в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4165) — Прочитать начало объекта расширенного типа, проверить точный размер в байтах и записать тип в type.

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Пример: `document\binary\QCBORDecode_GetNthTag`

Декодирование CBOR D9 03 E8 01 и получение тега 1000 целочисленного элемента 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_qcbor\capi_d5ae757195ca7bc1(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L70)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pItem`, `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3942) — Проверить, находится ли курсор в конце входных данных.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4124) — Получить и сбросить ошибку декодирования.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4136) — Получить закодированные байты массива.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4180) — Декодировать следующий элемент как текст base64.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4224) — Декодировать следующий элемент как текст base64URL.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4946) — Получить ошибку декодирования.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5192) — Получить байты, составляющие словарь.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5328) — Декодировать следующий элемент как регулярное выражение.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5665) — Инициализировать контекст декодера CBOR.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5679) — Проверить, означает ли ошибка некорректную структуру CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5705) — Проверить, допускает ли ошибка декодирования восстановление.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5770)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5985)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6000) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6012) — Переместить курсор обхода в начало отображения, массива, CBOR в байтовой строке или входных данных.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6037) — Вручную установить состояние ошибки или пользовательскую ошибку.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6050) — Настроить MemPool для выделения памяти под строки неопределённой длины.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6064) — Задать пользовательское средство выделения памяти для строк неопределённой длины.
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6079) — Получить текущее смещение курсора обхода во входном CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9338) — Получить длину входного буфера.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9387) — Получить состояние ошибки.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9447) — Прочитать `UsefulBuf` из входного буфера.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9499) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9705) — Получить позицию конца данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9717) — Получить текущее состояние ошибки.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9729) — Получить указатель и длину неиспользованной части выходного буфера.
- [`document\binary\apr_base64_decode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2844) — Декодировать строку в обычный текст.
- [`document\binary\apr_base64_decode_len`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2870) — Получить максимальную длину буфера для декодирования заданной строки в обычный текст.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1178)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1339)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1484)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1589)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2125)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2454)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2480)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2505)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2518)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2583)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2596)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2688)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2701)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2740)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2753)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3718) — Прочитать и отбросить следующий объект.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3730) — Завершить чтение массива.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3766) — Завершить чтение словаря.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3790) — Завершить чтение заданного типа.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4080) — Прочитать строку из заданного списка и вернуть её индекс.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4094) — Прочитать строку из заданного списка и вернуть её индекс; при отсутствии совпадения вернуть `count`.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4179) — Прочитать логическое значение; если оно не false, установить mpack_error_type.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4229) — Прочитать 16-битное знаковое целое.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4241) — Прочитать 16-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4254) — Прочитать 16-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4268) — Прочитать 32-битное знаковое целое.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4280) — Прочитать 32-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4293) — Прочитать 32-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4307) — Прочитать 64-битное знаковое целое.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4319) — Прочитать 64-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4332) — Прочитать 64-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4346) — Прочитать 8-битное знаковое целое.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4358) — Прочитать 8-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4371) — Прочитать 8-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4112) — Проверить успешное завершение декодирования.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5717) — Получить число уже прочитанных байтов.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
