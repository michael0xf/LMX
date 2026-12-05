# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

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

- `document\binary\QCBORDecode_EnterArray` — Войти в массив для декодирования в режиме с ограничением границ.
- `document\binary\QCBORDecode_EnterArrayFromMapN`
- `document\binary\QCBORDecode_EnterArrayFromMapSZ`
- `document\binary\QCBORDecode_EnterBstrWrapped` — Декодировать CBOR внутри строки байтов.
- `document\binary\QCBORDecode_EnterBstrWrappedFromMapN`
- `document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`
- `document\binary\QCBORDecode_EnterMap` — Войти в словарь для декодирования и поиска.
- `document\binary\QCBORDecode_EnterMapFromMapN`
- `document\binary\QCBORDecode_EnterMapFromMapSZ`
- `document\binary\QCBORDecode_ExitArray` — Выйти из ранее открытого для декодирования массива.
- `document\binary\QCBORDecode_ExitBstrWrapped` — Выйти из ранее открытого CBOR, обёрнутого в строку байтов.
- `document\binary\QCBORDecode_ExitMap` — Выйти из ранее открытого для декодирования словаря.
- `document\binary\QCBORDecode_GetArrayFromMapN`
- `document\binary\QCBORDecode_GetArrayFromMapSZ`
- `document\binary\QCBORDecode_GetB64InMapN`
- `document\binary\QCBORDecode_GetB64InMapSZ`
- `document\binary\QCBORDecode_GetB64URLInMapN`
- `document\binary\QCBORDecode_GetB64URLInMapSZ`
- `document\binary\QCBORDecode_GetBigFloatBigInMapN`
- `document\binary\QCBORDecode_GetBigFloatBigInMapSZ`
- `document\binary\QCBORDecode_GetBigFloatInMapN`
- `document\binary\QCBORDecode_GetBigFloatInMapSZ`
- `document\binary\QCBORDecode_GetBignumInMapN`
- `document\binary\QCBORDecode_GetBignumInMapSZ`
- `document\binary\QCBORDecode_GetBinaryUUIDInMapN`
- `document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`
- `document\binary\QCBORDecode_GetBoolInMapN`
- `document\binary\QCBORDecode_GetBoolInMapSZ`
- `document\binary\QCBORDecode_GetByteStringInMapN`
- `document\binary\QCBORDecode_GetByteStringInMapSZ`
- `document\binary\QCBORDecode_GetDateStringInMapN`
- `document\binary\QCBORDecode_GetDateStringInMapSZ`
- `document\binary\QCBORDecode_GetDaysStringInMapN`
- `document\binary\QCBORDecode_GetDaysStringInMapSZ`
- `document\binary\QCBORDecode_GetDecimalFractionBigInMapN`
- `document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`
- `document\binary\QCBORDecode_GetDecimalFractionInMapN`
- `document\binary\QCBORDecode_GetDecimalFractionInMapSZ`
- `document\binary\QCBORDecode_GetDoubleConvertAllInMapN`
- `document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetDoubleConvertInMapN`
- `document\binary\QCBORDecode_GetDoubleConvertInMapSZ`
- `document\binary\QCBORDecode_GetDoubleInMapN`
- `document\binary\QCBORDecode_GetDoubleInMapSZ`
- `document\binary\QCBORDecode_GetEpochDateInMapN`
- `document\binary\QCBORDecode_GetEpochDateInMapSZ`
- `document\binary\QCBORDecode_GetEpochDaysInMapN`
- `document\binary\QCBORDecode_GetEpochDaysInMapSZ`
- `document\binary\QCBORDecode_GetInt64ConvertAllInMapN`
- `document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetInt64ConvertInMapN`
- `document\binary\QCBORDecode_GetInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_GetInt64InMapN`
- `document\binary\QCBORDecode_GetInt64InMapSZ`
- `document\binary\QCBORDecode_GetItemInMapN` — Получить элемент словаря по метке и типу.
- `document\binary\QCBORDecode_GetItemInMapSZ`
- `document\binary\QCBORDecode_GetItemsInMap` — Получить несколько помеченных элементов словаря CBOR.
- `document\binary\QCBORDecode_GetItemsInMapWithCallback` — Получить сразу группу помеченных элементов словаря с помощью callback.
- `document\binary\QCBORDecode_GetMIMEMessageInMapN`
- `document\binary\QCBORDecode_GetMIMEMessageInMapSZ`
- `document\binary\QCBORDecode_GetMapFromMapN`
- `document\binary\QCBORDecode_GetMapFromMapSZ`
- `document\binary\QCBORDecode_GetNullInMapN`
- `document\binary\QCBORDecode_GetNullInMapSZ`
- `document\binary\QCBORDecode_GetRegexInMapN`
- `document\binary\QCBORDecode_GetRegexInMapSZ`
- `document\binary\QCBORDecode_GetSimpleInMapN`
- `document\binary\QCBORDecode_GetSimpleInMapSZ`
- `document\binary\QCBORDecode_GetTextStringInMapN`
- `document\binary\QCBORDecode_GetTextStringInMapSZ`
- `document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`
- `document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetUInt64ConvertInMapN`
- `document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_GetUInt64InMapN`
- `document\binary\QCBORDecode_GetUInt64InMapSZ`
- `document\binary\QCBORDecode_GetURIInMapN`
- `document\binary\QCBORDecode_GetURIInMapSZ`
- `document\binary\QCBORDecode_GetUndefinedInMapN`
- `document\binary\QCBORDecode_GetUndefinedInMapSZ`
- `document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`
- `document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`
- `document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`
- `document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`
- `document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`
- `document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_Private_GetTaggedStringInMapN`
- `document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`
- `document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`
- `document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`
- `document\binary\cmp_read_array`
- `document\binary\cmp_read_map`
- `document\binary\mpack_expect_array` — Прочитать начало массива и вернуть число элементов.
- `document\binary\mpack_expect_array_alloc_impl`
- `document\binary\mpack_expect_array_match` — Прочитать начало массива точно заданного размера.
- `document\binary\mpack_expect_array_max` — Прочитать начало массива не более чем из max_count элементов и вернуть их число.
- `document\binary\mpack_expect_array_max_or_nil` — Прочитать nil или начало массива не более чем из max_count элементов; вернуть признак массива и число элементов в count.
- `document\binary\mpack_expect_array_or_nil` — Прочитать nil или начало массива; вернуть признак массива и число элементов в count.
- `document\binary\mpack_expect_array_range` — Прочитать начало массива с числом элементов в заданном диапазоне и вернуть их число.

### Числа и логические значения

- `document\binary\QCBORDecode_GetBigFloat` — Декодировать следующий элемент как большое число с плавающей точкой.
- `document\binary\QCBORDecode_GetBigFloatBig` — Декодировать следующий элемент как большое число с плавающей точкой и мантиссой произвольной точности.
- `document\binary\QCBORDecode_GetBignum` — Декодировать следующий элемент как число произвольной точности.
- `document\binary\QCBORDecode_GetBool` — Декодировать следующий элемент как логическое значение.
- `document\binary\QCBORDecode_GetDecimalFraction` — Декодировать следующий элемент как десятичную дробь.
- `document\binary\QCBORDecode_GetDecimalFractionBig` — Декодировать следующий элемент как десятичную дробь с мантиссой произвольной точности.
- `document\binary\QCBORDecode_GetDouble` — Декодировать следующий элемент как число двойной точности.
- `document\binary\QCBORDecode_GetDoubleConvert` — Декодировать следующий элемент как число двойной точности с базовым преобразованием.
- `document\binary\QCBORDecode_GetDoubleConvertAll` — Декодировать следующий элемент как число двойной точности с преобразованием.
- `document\binary\QCBORDecode_GetInt64` — Декодировать следующий элемент как 64-битное целое число со знаком.
- `document\binary\QCBORDecode_GetInt64Convert` — Декодировать следующий элемент как 64-битное целое число со знаком с базовыми преобразованиями.
- `document\binary\QCBORDecode_GetInt64ConvertAll` — Декодировать следующий элемент как 64-битное целое число со знаком с преобразованиями.
- `document\binary\QCBORDecode_GetUInt64` — Декодировать следующий элемент как 64-битное беззнаковое целое число.
- `document\binary\QCBORDecode_GetUInt64Convert` — Декодировать следующий элемент как 64-битное беззнаковое целое число с базовыми преобразованиями.
- `document\binary\QCBORDecode_GetUInt64ConvertAll` — Декодировать следующий элемент как 64-битное беззнаковое целое число с преобразованиями.
- `document\binary\QCBORDecode_Private_GetDoubleConvert`
- `document\binary\QCBORDecode_Private_GetInt64Convert`
- `document\binary\QCBORDecode_Private_GetUInt64Convert`
- `document\binary\QCBOR_Int64ToInt16`
- `document\binary\QCBOR_Int64ToInt32` — Безопасно преобразовать `int64_t` в целочисленные типы меньшего размера.
- `document\binary\QCBOR_Int64ToInt8`
- `document\binary\QCBOR_Int64ToUInt16`
- `document\binary\QCBOR_Int64ToUInt32`
- `document\binary\QCBOR_Int64ToUInt64`
- `document\binary\QCBOR_Int64ToUInt8`
- `document\binary\UsefulInputBuf_GetDouble` — Прочитать `double` из входного буфера.
- `document\binary\UsefulInputBuf_GetFloat` — Прочитать `float` из входного буфера.
- `document\binary\UsefulInputBuf_GetUint16` — Прочитать `uint16_t` из входного буфера.
- `document\binary\UsefulInputBuf_GetUint32` — Прочитать `uint32_t` из входного буфера.
- `document\binary\UsefulInputBuf_GetUint64` — Прочитать `uint64_t` из входного буфера.
- `document\binary\cbor_value_get_boolean`
- `document\binary\cbor_value_get_double`
- `document\binary\cbor_value_get_float`
- `document\binary\cbor_value_get_half_float`
- `document\binary\cbor_value_get_half_float_as_float`
- `document\binary\cbor_value_get_int`
- `document\binary\cbor_value_get_int64`
- `document\binary\cbor_value_get_int64_checked`
- `document\binary\cbor_value_get_int_checked`
- `document\binary\cbor_value_get_raw_integer`
- `document\binary\cbor_value_get_uint64`
- `document\binary\cmp_read_bool`
- `document\binary\cmp_read_bool_as_u8`
- `document\binary\cmp_read_decimal`
- `document\binary\cmp_read_double`
- `document\binary\cmp_read_float`
- `document\binary\cmp_read_int`
- `document\binary\cmp_read_integer`
- `document\binary\cmp_read_s16`
- `document\binary\cmp_read_s32`
- `document\binary\cmp_read_s64`
- `document\binary\cmp_read_s8`
- `document\binary\cmp_read_u16`
- `document\binary\cmp_read_u32`
- `document\binary\cmp_read_u64`
- `document\binary\cmp_read_u8`
- `document\binary\cmp_read_uint`
- `document\binary\cmp_read_uinteger`
- `document\binary\mpack_expect_bool`
- `document\binary\mpack_expect_double` — Прочитать число и вернуть double.
- `document\binary\mpack_expect_double_range` — Прочитать число с проверкой заданного диапазона и вернуть double.
- `document\binary\mpack_expect_double_strict`
- `document\binary\mpack_expect_float` — Прочитать число и вернуть float.
- `document\binary\mpack_expect_float_range` — Прочитать число с проверкой заданного диапазона и вернуть float.
- `document\binary\mpack_expect_float_strict`

### Строки, байты и специальные значения

- `document\binary\QCBORDecode_GetBinaryUUID` — Декодировать следующий элемент как UUID.
- `document\binary\QCBORDecode_GetByteString` — Декодировать следующий элемент как строку байтов.
- `document\binary\QCBORDecode_GetDateString` — Декодировать следующий элемент как строку даты.
- `document\binary\QCBORDecode_GetDaysString` — Декодировать следующий элемент как строку даты без времени.
- `document\binary\QCBORDecode_GetEpochDate` — Декодировать следующий элемент как дату, отсчитываемую от эпохи.
- `document\binary\QCBORDecode_GetEpochDays` — Декодировать следующий элемент как число дней от эпохи.
- `document\binary\QCBORDecode_GetMIMEMessage` — Декодировать следующий элемент как сообщение MIME.
- `document\binary\QCBORDecode_GetNext` — Обойти дерево от родителя к потомкам, как QCBORDecode_VGetNext(), без внутреннего состояния ошибки.
- `document\binary\QCBORDecode_GetNextWithTags`
- `document\binary\QCBORDecode_GetNthTag` — Получить номера тегов элемента.
- `document\binary\QCBORDecode_GetNthTagOfLast` — Получить номера тегов последнего декодированного элемента.
- `document\binary\QCBORDecode_GetNull` — Декодировать следующий элемент как `null`.
- `document\binary\QCBORDecode_GetSimple` — Декодировать следующий элемент как простое значение CBOR.
- `document\binary\QCBORDecode_GetTextString` — Декодировать следующий элемент как текстовую строку.
- `document\binary\QCBORDecode_GetURI` — Декодировать следующий элемент как URI.
- `document\binary\QCBORDecode_GetUndefined` — Декодировать следующий элемент как значение CBOR `undefined`.
- `document\binary\QCBORDecode_IsTagged`
- `document\binary\QCBORDecode_PeekNext` — Посмотреть следующий элемент без его потребления и без использования внутреннего состояния ошибки.
- `document\binary\QCBORDecode_Private_GetMIME`
- `document\binary\QCBORDecode_Private_GetTaggedString`
- `document\binary\QCBORDecode_SetCallerConfiguredTagList`
- `document\binary\QCBORDecode_VGetNext`
- `document\binary\QCBORDecode_VGetNextConsume` — Получить следующий элемент, полностью прочитав его, если это словарь или массив.
- `document\binary\QCBORDecode_VPeekNext` — Посмотреть следующий элемент без его потребления.
- `document\binary\UsefulInputBuf_GetByte` — Прочитать байт из входного буфера.
- `document\binary\UsefulInputBuf_GetBytes` — Получить указатель на байты входного буфера.
- `document\binary\apr_base64_decode_binary` — Декодировать Base64 в двоичные данные.
- `document\binary\cbor_value_get_byte_string_chunk`
- `document\binary\cbor_value_get_next_byte`
- `document\binary\cbor_value_get_simple_type`
- `document\binary\cbor_value_get_string_chunk_size`
- `document\binary\cbor_value_get_string_length`
- `document\binary\cbor_value_get_tag`
- `document\binary\cbor_value_get_text_string_chunk`
- `document\binary\cmp_read_bin`
- `document\binary\cmp_read_bin_size`
- `document\binary\cmp_read_ext`
- `document\binary\cmp_read_ext16`
- `document\binary\cmp_read_ext16_marker`
- `document\binary\cmp_read_ext32`
- `document\binary\cmp_read_ext32_marker`
- `document\binary\cmp_read_ext8`
- `document\binary\cmp_read_ext8_marker`
- `document\binary\cmp_read_ext_marker`
- `document\binary\cmp_read_fixext1`
- `document\binary\cmp_read_fixext16`
- `document\binary\cmp_read_fixext16_marker`
- `document\binary\cmp_read_fixext1_marker`
- `document\binary\cmp_read_fixext2`
- `document\binary\cmp_read_fixext2_marker`
- `document\binary\cmp_read_fixext4`
- `document\binary\cmp_read_fixext4_marker`
- `document\binary\cmp_read_fixext8`
- `document\binary\cmp_read_fixext8_marker`
- `document\binary\cmp_read_nil`
- `document\binary\cmp_read_str`
- `document\binary\cmp_read_str_size`
- `document\binary\mpack_done_bin` — Завершить чтение двоичного блока.
- `document\binary\mpack_done_ext` — Завершить чтение двоичного блока расширенного типа.
- `document\binary\mpack_done_str` — Завершить чтение строки.
- `document\binary\mpack_expect_bin` — Прочитать начало двоичного блока и вернуть размер в байтах.
- `document\binary\mpack_expect_bin_alloc` — Прочитать двоичный блок с ограничением максимального размера, выделив память для данных.
- `document\binary\mpack_expect_bin_buf` — Прочитать двоичный блок в указанный буфер и вернуть размер в байтах.
- `document\binary\mpack_expect_bin_max` — Прочитать начало двоичного блока и проверить, что размер не превышает заданного числа байтов.
- `document\binary\mpack_expect_bin_size` — Прочитать начало двоичного блока и проверить точное совпадение размера с заданным числом байтов.
- `document\binary\mpack_expect_bin_size_buf` — Прочитать двоичный блок точно заданного размера в указанный буфер.
- `document\binary\mpack_expect_cstr` — Прочитать строку в указанный буфер, проверить отсутствие NUL внутри и добавить завершающий NUL.
- `document\binary\mpack_expect_cstr_alloc` — Выделить память и прочитать строку без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- `document\binary\mpack_expect_cstr_match` — Прочитать строку и проверить точное совпадение с заданной строкой с завершающим NUL.
- `document\binary\mpack_expect_ext` — Прочитать начало объекта расширенного типа, вернуть размер в байтах и записать тип в type.
- `document\binary\mpack_expect_ext_alloc` — Прочитать данные расширенного типа с ограничением размера, выделить память и записать тип в type.
- `document\binary\mpack_expect_ext_buf` — Прочитать данные расширенного типа в буфер, вернуть размер в байтах и записать тип в type.
- `document\binary\mpack_expect_ext_max` — Прочитать начало объекта расширенного типа, проверить ограничение размера в байтах и записать тип в type.
- `document\binary\mpack_expect_ext_size` — Прочитать начало объекта расширенного типа, проверить точный размер в байтах и записать тип в type.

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

- `document\binary\QCBORDecode_EndCheck` — Проверить, находится ли курсор в конце входных данных.
- `document\binary\QCBORDecode_GetAndResetError` — Получить и сбросить ошибку декодирования.
- `document\binary\QCBORDecode_GetArray` — Получить закодированные байты массива.
- `document\binary\QCBORDecode_GetB64` — Декодировать следующий элемент как текст base64.
- `document\binary\QCBORDecode_GetB64URL` — Декодировать следующий элемент как текст base64URL.
- `document\binary\QCBORDecode_GetError` — Получить ошибку декодирования.
- `document\binary\QCBORDecode_GetMap` — Получить байты, составляющие словарь.
- `document\binary\QCBORDecode_GetRegex` — Декодировать следующий элемент как регулярное выражение.
- `document\binary\QCBORDecode_Init` — Инициализировать контекст декодера CBOR.
- `document\binary\QCBORDecode_IsNotWellFormedError` — Проверить, означает ли ошибка некорректную структуру CBOR.
- `document\binary\QCBORDecode_IsUnrecoverableError` — Проверить, допускает ли ошибка декодирования восстановление.
- `document\binary\QCBORDecode_Private_GetArrayOrMap`
- `document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`
- `document\binary\QCBORDecode_RetrieveUndecodedInput` — Получить ещё не декодированную часть входного буфера.
- `document\binary\QCBORDecode_Rewind` — Переместить курсор обхода в начало отображения, массива, CBOR в байтовой строке или входных данных.
- `document\binary\QCBORDecode_SetError` — Вручную установить состояние ошибки или пользовательскую ошибку.
- `document\binary\QCBORDecode_SetMemPool` — Настроить MemPool для выделения памяти под строки неопределённой длины.
- `document\binary\QCBORDecode_SetUpAllocator` — Задать пользовательское средство выделения памяти для строк неопределённой длины.
- `document\binary\QCBORDecode_Tell` — Получить текущее смещение курсора обхода во входном CBOR.
- `document\binary\UsefulInputBuf_GetBufferLength` — Получить длину входного буфера.
- `document\binary\UsefulInputBuf_GetError` — Получить состояние ошибки.
- `document\binary\UsefulInputBuf_GetUsefulBuf` — Прочитать `UsefulBuf` из входного буфера.
- `document\binary\UsefulInputBuf_RetrieveUndecodedInput` — Получить ещё не декодированную часть входного буфера.
- `document\binary\UsefulOutBuf_GetEndPosition` — Получить позицию конца данных в UsefulOutBuf.
- `document\binary\UsefulOutBuf_GetError` — Получить текущее состояние ошибки.
- `document\binary\UsefulOutBuf_GetOutPlace` — Получить указатель и длину неиспользованной части выходного буфера.
- `document\binary\apr_base64_decode` — Декодировать строку в обычный текст.
- `document\binary\apr_base64_decode_len` — Получить максимальную длину буфера для декодирования заданной строки в обычный текст.
- `document\binary\cbor_parser_init_reader`
- `document\binary\cbor_value_get_array_length`
- `document\binary\cbor_value_get_map_length`
- `document\binary\cbor_value_get_type`
- `document\binary\cmp_read_char`
- `document\binary\cmp_read_long`
- `document\binary\cmp_read_nfix`
- `document\binary\cmp_read_object`
- `document\binary\cmp_read_pfix`
- `document\binary\cmp_read_sfix`
- `document\binary\cmp_read_short`
- `document\binary\cmp_read_uchar`
- `document\binary\cmp_read_ufix`
- `document\binary\cmp_read_ulong`
- `document\binary\cmp_read_ushort`
- `document\binary\mpack_discard` — Прочитать и отбросить следующий объект.
- `document\binary\mpack_done_array` — Завершить чтение массива.
- `document\binary\mpack_done_map` — Завершить чтение словаря.
- `document\binary\mpack_done_type` — Завершить чтение заданного типа.
- `document\binary\mpack_expect_enum` — Прочитать строку из заданного списка и вернуть её индекс.
- `document\binary\mpack_expect_enum_optional` — Прочитать строку из заданного списка и вернуть её индекс; при отсутствии совпадения вернуть `count`.
- `document\binary\mpack_expect_false` — Прочитать логическое значение; если оно не false, установить mpack_error_type.
- `document\binary\mpack_expect_i16` — Прочитать 16-битное знаковое целое.
- `document\binary\mpack_expect_i16_max` — Прочитать 16-битное знаковое целое в диапазоне от 0 до max_value.
- `document\binary\mpack_expect_i16_range` — Прочитать 16-битное знаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_i32` — Прочитать 32-битное знаковое целое.
- `document\binary\mpack_expect_i32_max` — Прочитать 32-битное знаковое целое в диапазоне от 0 до max_value.
- `document\binary\mpack_expect_i32_range` — Прочитать 32-битное знаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_i64` — Прочитать 64-битное знаковое целое.
- `document\binary\mpack_expect_i64_max` — Прочитать 64-битное знаковое целое в диапазоне от 0 до max_value.
- `document\binary\mpack_expect_i64_range` — Прочитать 64-битное знаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_i8` — Прочитать 8-битное знаковое целое.
- `document\binary\mpack_expect_i8_max` — Прочитать 8-битное знаковое целое в диапазоне от 0 до max_value.
- `document\binary\mpack_expect_i8_range` — Прочитать 8-битное знаковое целое с проверкой заданного диапазона.
- `document\binary\QCBORDecode_Finish` — Проверить успешное завершение декодирования.
- `document\binary\QCBORDecode_PartialFinish` — Получить число уже прочитанных байтов.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
