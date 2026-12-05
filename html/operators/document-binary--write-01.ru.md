# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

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

- `document\binary\QCBOREncode_AddB64TextToMap`
- `document\binary\QCBOREncode_AddB64TextToMapN`
- `document\binary\QCBOREncode_AddB64URLTextToMap`
- `document\binary\QCBOREncode_AddB64URLTextToMapN`
- `document\binary\QCBOREncode_AddBigFloatBigNumToMap`
- `document\binary\QCBOREncode_AddBigFloatBigNumToMapN`
- `document\binary\QCBOREncode_AddBigFloatToMap`
- `document\binary\QCBOREncode_AddBigFloatToMapN`
- `document\binary\QCBOREncode_AddBinaryUUIDToMap`
- `document\binary\QCBOREncode_AddBinaryUUIDToMapN`
- `document\binary\QCBOREncode_AddBoolToMap`
- `document\binary\QCBOREncode_AddBoolToMapN`
- `document\binary\QCBOREncode_AddBoolToMapSZ`
- `document\binary\QCBOREncode_AddBytesLenOnlyToMap`
- `document\binary\QCBOREncode_AddBytesLenOnlyToMapN`
- `document\binary\QCBOREncode_AddBytesToMap`
- `document\binary\QCBOREncode_AddBytesToMapN`
- `document\binary\QCBOREncode_AddBytesToMapSZ`
- `document\binary\QCBOREncode_AddDateEpochToMap`
- `document\binary\QCBOREncode_AddDateEpochToMapN`
- `document\binary\QCBOREncode_AddDateStringToMap`
- `document\binary\QCBOREncode_AddDateStringToMapN`
- `document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`
- `document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`
- `document\binary\QCBOREncode_AddDecimalFractionToMap`
- `document\binary\QCBOREncode_AddDecimalFractionToMapN`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMap`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`
- `document\binary\QCBOREncode_AddDoubleToMap`
- `document\binary\QCBOREncode_AddDoubleToMapN`
- `document\binary\QCBOREncode_AddDoubleToMapSZ`
- `document\binary\QCBOREncode_AddEncodedToMap`
- `document\binary\QCBOREncode_AddEncodedToMapN`
- `document\binary\QCBOREncode_AddEncodedToMapSZ`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMap`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMapN`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`
- `document\binary\QCBOREncode_AddFloatToMap`
- `document\binary\QCBOREncode_AddFloatToMapN`
- `document\binary\QCBOREncode_AddFloatToMapSZ`
- `document\binary\QCBOREncode_AddInt64ToMap`
- `document\binary\QCBOREncode_AddInt64ToMapN`
- `document\binary\QCBOREncode_AddInt64ToMapSZ`
- `document\binary\QCBOREncode_AddMIMEDataToMap`
- `document\binary\QCBOREncode_AddMIMEDataToMapN`
- `document\binary\QCBOREncode_AddNULLToMap`
- `document\binary\QCBOREncode_AddNULLToMapN`
- `document\binary\QCBOREncode_AddNULLToMapSZ`
- `document\binary\QCBOREncode_AddNegativeBignumToMap`
- `document\binary\QCBOREncode_AddNegativeBignumToMapN`
- `document\binary\QCBOREncode_AddPositiveBignumToMap`
- `document\binary\QCBOREncode_AddPositiveBignumToMapN`
- `document\binary\QCBOREncode_AddRegexToMap`
- `document\binary\QCBOREncode_AddRegexToMapN`
- `document\binary\QCBOREncode_AddSZStringToMap`
- `document\binary\QCBOREncode_AddSZStringToMapN`
- `document\binary\QCBOREncode_AddSZStringToMapSZ`
- `document\binary\QCBOREncode_AddSimpleToMap`
- `document\binary\QCBOREncode_AddSimpleToMapN`
- `document\binary\QCBOREncode_AddSimpleToMapSZ`
- `document\binary\QCBOREncode_AddTB64TextToMapN`
- `document\binary\QCBOREncode_AddTB64TextToMapSZ`
- `document\binary\QCBOREncode_AddTB64URLTextToMapN`
- `document\binary\QCBOREncode_AddTB64URLTextToMapSZ`
- `document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`
- `document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`
- `document\binary\QCBOREncode_AddTBigFloatToMapN`
- `document\binary\QCBOREncode_AddTBigFloatToMapSZ`
- `document\binary\QCBOREncode_AddTBinaryUUIDToMapN`
- `document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`
- `document\binary\QCBOREncode_AddTDateEpochToMapN`
- `document\binary\QCBOREncode_AddTDateEpochToMapSZ`
- `document\binary\QCBOREncode_AddTDateStringToMapN`
- `document\binary\QCBOREncode_AddTDateStringToMapSZ`
- `document\binary\QCBOREncode_AddTDaysEpochToMapN`
- `document\binary\QCBOREncode_AddTDaysEpochToMapSZ`
- `document\binary\QCBOREncode_AddTDaysStringToMapN`
- `document\binary\QCBOREncode_AddTDaysStringToMapSZ`
- `document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`
- `document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`
- `document\binary\QCBOREncode_AddTDecimalFractionToMapN`
- `document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`
- `document\binary\QCBOREncode_AddTMIMEDataToMapN`
- `document\binary\QCBOREncode_AddTMIMEDataToMapSZ`
- `document\binary\QCBOREncode_AddTNegativeBignumToMapN`
- `document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`
- `document\binary\QCBOREncode_AddTPositiveBignumToMapN`
- `document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`
- `document\binary\QCBOREncode_AddTRegexToMapN`
- `document\binary\QCBOREncode_AddTRegexToMapSZ`
- `document\binary\QCBOREncode_AddTURIToMapN`
- `document\binary\QCBOREncode_AddTURIToMapSZ`
- `document\binary\QCBOREncode_AddTextToMap`
- `document\binary\QCBOREncode_AddTextToMapN`
- `document\binary\QCBOREncode_AddTextToMapSZ`
- `document\binary\QCBOREncode_AddUInt64ToMap`
- `document\binary\QCBOREncode_AddUInt64ToMapN`
- `document\binary\QCBOREncode_AddUInt64ToMapSZ`
- `document\binary\QCBOREncode_AddURIToMap`
- `document\binary\QCBOREncode_AddURIToMapN`
- `document\binary\QCBOREncode_AddUndefToMap`
- `document\binary\QCBOREncode_AddUndefToMapN`
- `document\binary\QCBOREncode_AddUndefToMapSZ`
- `document\binary\QCBOREncode_BstrWrapInMap`
- `document\binary\QCBOREncode_BstrWrapInMapN`
- `document\binary\QCBOREncode_BstrWrapInMapSZ`
- `document\binary\QCBOREncode_CloseArray` — Закрыть открытый массив.
- `document\binary\QCBOREncode_CloseArrayIndefiniteLength` — Закрыть открытый массив неопределённой длины.
- `document\binary\QCBOREncode_CloseBstrWrap`
- `document\binary\QCBOREncode_CloseBstrWrap2` — Закрыть обёртывающую строку байтов `bstr`.
- `document\binary\QCBOREncode_CloseBytes` — Завершить строку байтов, записанную непосредственно в кодируемые данные.
- `document\binary\QCBOREncode_CloseMap` — Закрыть открытый словарь.
- `document\binary\QCBOREncode_CloseMapIndefiniteLength` — Закрыть открытый словарь неопределённой длины.
- `document\binary\QCBOREncode_OpenArray` — Начать добавление элементов в массив.
- `document\binary\QCBOREncode_OpenArrayInMap`
- `document\binary\QCBOREncode_OpenArrayInMapN`
- `document\binary\QCBOREncode_OpenArrayInMapSZ`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLength` — Начать добавление элементов в массив неопределённой длины.
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`
- `document\binary\QCBOREncode_OpenBytes` — Подготовить запись байтовой строки непосредственно в кодируемый вывод.
- `document\binary\QCBOREncode_OpenBytesInMapN`
- `document\binary\QCBOREncode_OpenBytesInMapSZ`
- `document\binary\QCBOREncode_OpenMap` — Начать добавление элементов в отображение.
- `document\binary\QCBOREncode_OpenMapInMap`
- `document\binary\QCBOREncode_OpenMapInMapN`
- `document\binary\QCBOREncode_OpenMapInMapSZ`
- `document\binary\QCBOREncode_OpenMapIndefiniteLength` — Начать добавление элементов в отображение неопределённой длины.
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`
- `document\binary\QCBOREncode_Private_CloseMapOrArray`
- `document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`
- `document\binary\QCBOREncode_Private_OpenMapOrArray`
- `document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`
- `document\binary\cbor_encoder_close_container`
- `document\binary\cbor_encoder_close_container_checked`
- `document\binary\cmp_write_array`
- `document\binary\cmp_write_array16`
- `document\binary\cmp_write_array32`

### Числа и логические значения

- `document\binary\QCBOREncode_AddBigFloat`
- `document\binary\QCBOREncode_AddBigFloatBigNum`
- `document\binary\QCBOREncode_AddBool` — Добавить логическое значение.
- `document\binary\QCBOREncode_AddDecimalFraction`
- `document\binary\QCBOREncode_AddDecimalFractionBigNum`
- `document\binary\QCBOREncode_AddDouble` — Добавить число двойной точности с плавающей точкой в кодируемые данные.
- `document\binary\QCBOREncode_AddDoubleNoPreferred` — Добавить число двойной точности без выбора предпочтительного кодирования.
- `document\binary\QCBOREncode_AddFloat` — Добавить число одинарной точности с плавающей точкой в кодируемые данные.
- `document\binary\QCBOREncode_AddFloatNoPreferred` — Добавить число одинарной точности без выбора предпочтительного кодирования.
- `document\binary\QCBOREncode_AddInt64` — Добавить 64-битное целое число со знаком в кодируемые данные.
- `document\binary\QCBOREncode_AddNegativeBignum`
- `document\binary\QCBOREncode_AddPositiveBignum`
- `document\binary\QCBOREncode_AddTBigFloat` — Добавить большое число с плавающей точкой в кодируемые данные.
- `document\binary\QCBOREncode_AddTBigFloatBigNum` — Добавить большое число с плавающей точкой и мантиссой произвольной точности в кодируемые данные.
- `document\binary\QCBOREncode_AddTDecimalFraction` — Добавить десятичную дробь в кодируемые данные.
- `document\binary\QCBOREncode_AddTDecimalFractionBigNum` — Добавить десятичную дробь с мантиссой произвольной точности в кодируемые данные.
- `document\binary\QCBOREncode_AddTNegativeBignum` — Добавить отрицательное число произвольной точности в кодируемые данные.
- `document\binary\QCBOREncode_AddTPositiveBignum` — Добавить положительное число произвольной точности в кодируемые данные.
- `document\binary\QCBOREncode_AddUInt64` — Добавить 64-битное беззнаковое целое число в кодируемые данные.
- `document\binary\QCBOREncode_Private_AddPreferredDouble`
- `document\binary\QCBOREncode_Private_AddPreferredFloat`
- `document\binary\UsefulOutBuf_AppendDouble` — Добавить `double` в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendFloat` — Добавить `float` в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendUint16` — Добавить целое число в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendUint32` — Добавить целое число в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendUint64` — Добавить целое число в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_InsertDouble` — Вставить значение double в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertFloat` — Вставить значение float в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint16` — Вставить 16-битное целое число в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint32` — Вставить 32-битное целое число в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint64` — Вставить 64-битное целое число в UsefulOutBuf.
- `document\binary\cbor_encode_boolean`
- `document\binary\cbor_encode_double`
- `document\binary\cbor_encode_float`
- `document\binary\cbor_encode_float_as_half_float`
- `document\binary\cbor_encode_floating_point`
- `document\binary\cbor_encode_half_float`
- `document\binary\cbor_encode_int`
- `document\binary\cbor_encode_negative_int`
- `document\binary\cbor_encode_uint`
- `document\binary\cmp_write_bool`
- `document\binary\cmp_write_decimal`
- `document\binary\cmp_write_double`

### Строки, байты и специальные значения

- `document\binary\QCBOREncode_AddB64Text`
- `document\binary\QCBOREncode_AddB64URLText`
- `document\binary\QCBOREncode_AddBinaryUUID`
- `document\binary\QCBOREncode_AddBytes` — Добавить строку байтов в кодируемые данные.
- `document\binary\QCBOREncode_AddBytesLenOnly`
- `document\binary\QCBOREncode_AddDateEpoch`
- `document\binary\QCBOREncode_AddDateString`
- `document\binary\QCBOREncode_AddMIMEData`
- `document\binary\QCBOREncode_AddNULL` — Добавить `NULL` в кодируемые данные.
- `document\binary\QCBOREncode_AddSZString` — Добавить строку UTF-8 в кодируемые данные.
- `document\binary\QCBOREncode_AddSimple` — Добавить простое значение.
- `document\binary\QCBOREncode_AddTB64Text` — Добавить текст Base64 в кодируемые данные.
- `document\binary\QCBOREncode_AddTB64URLText` — Добавить данные base64url в кодируемые данные.
- `document\binary\QCBOREncode_AddTBinaryUUID` — Добавить двоичный UUID в кодируемые данные.
- `document\binary\QCBOREncode_AddTDateEpoch` — Добавить дату, отсчитываемую от эпохи.
- `document\binary\QCBOREncode_AddTDateString` — Добавить строку даты в формате RFC 3339.
- `document\binary\QCBOREncode_AddTDaysEpoch` — Добавить дату как число дней от эпохи.
- `document\binary\QCBOREncode_AddTDaysString` — Добавить строку даты без времени.
- `document\binary\QCBOREncode_AddTMIMEData` — Добавить данные в кодировке MIME в кодируемый вывод.
- `document\binary\QCBOREncode_AddTURI` — Добавить текстовый URI в кодируемые данные.
- `document\binary\QCBOREncode_AddTag` — Добавить номер тега.
- `document\binary\QCBOREncode_AddText` — Добавить строку UTF-8 в кодируемые данные.
- `document\binary\QCBOREncode_AddURI`
- `document\binary\QCBOREncode_BstrWrap` — Начать кодирование CBOR, которое будет помещено в байтовую строку.
- `document\binary\QCBOREncode_CancelBstrWrap` — Отменить обёртывание в строку байтов.
- `document\binary\QCBOREncode_IsBufferNULL` — Проверить, равен ли NULL указатель на выходной буфер.
- `document\binary\QCBOREncode_SubString` — Получить фрагмент закодированного CBOR для криптографического хеширования.
- `document\binary\UsefulOutBuf_AppendByte` — Добавить байт в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendString` — Добавить строку с завершающим нулём в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_InsertByte` — Вставить байт в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertString` — Вставить строку с завершающим NUL в UsefulOutBuf.
- `document\binary\apr_base64_encode_binary` — Закодировать двоичные данные в Base64.
- `document\binary\apr_decode_base16_binary` — Декодировать base16 в двоичные данные.
- `document\binary\apr_decode_base32_binary` — Декодировать base32 или base32hex с заполнением или без него в двоичные данные.
- `document\binary\apr_decode_base64_binary` — Декодировать base64 или base64url с заполнением или без него в двоичные данные.
- `document\binary\apr_encode_base16_binary` — Закодировать двоичные данные в base16.
- `document\binary\apr_encode_base32_binary` — Закодировать двоичные данные в base32.
- `document\binary\apr_encode_base64_binary` — Закодировать двоичные данные в base64.
- `document\binary\apr_pdecode_base16_binary` — Декодировать base16 в двоичные данные и вернуть результат из пула.
- `document\binary\apr_pdecode_base32_binary` — Декодировать base32 или base32hex с заполнением или без него в двоичные данные и вернуть результат из пула.
- `document\binary\apr_pdecode_base64_binary` — Декодировать base64 или base64url с заполнением или без него в двоичные данные и вернуть результат из пула.
- `document\binary\apr_pencode_base16_binary` — Закодировать двоичные данные в base16 и вернуть результат из пула.
- `document\binary\apr_pencode_base32_binary` — Закодировать двоичные данные в base32 и вернуть результат из пула.
- `document\binary\apr_pencode_base64_binary` — Закодировать двоичные данные в base64 и вернуть результат из пула.
- `document\binary\cbor_encode_byte_string`
- `document\binary\cbor_encode_null`
- `document\binary\cbor_encode_simple_value`
- `document\binary\cbor_encode_tag`
- `document\binary\cbor_encode_text_string`
- `document\binary\cbor_encode_text_stringz`
- `document\binary\cbor_encode_undefined`
- `document\binary\cbor_encoder_get_extra_bytes_needed`
- `document\binary\cbor_value_finish_string_iteration`
- `document\binary\cmp_write_bin`
- `document\binary\cmp_write_bin16`
- `document\binary\cmp_write_bin16_marker`
- `document\binary\cmp_write_bin32`
- `document\binary\cmp_write_bin32_marker`
- `document\binary\cmp_write_bin8`
- `document\binary\cmp_write_bin8_marker`
- `document\binary\cmp_write_bin_marker`
- `document\binary\cmp_write_ext`
- `document\binary\cmp_write_ext16`
- `document\binary\cmp_write_ext16_marker`
- `document\binary\cmp_write_ext32`
- `document\binary\cmp_write_ext32_marker`
- `document\binary\cmp_write_ext8`
- `document\binary\cmp_write_ext8_marker`
- `document\binary\cmp_write_ext_marker`
- `document\binary\cmp_write_fixext1`
- `document\binary\cmp_write_fixext16`

### Состояние, буферы и завершение

- `document\binary\QCBOREncode_AddEncoded` — Добавить байты, уже закодированные в CBOR.
- `document\binary\QCBOREncode_AddRegex`
- `document\binary\QCBOREncode_AddTRegex` — Добавить регулярное выражение, совместимое с Perl.
- `document\binary\QCBOREncode_AddUndef` — Добавить `undef` в кодируемые данные.
- `document\binary\QCBOREncode_EncodeHead` — Закодировать заголовок элемента данных CBOR.
- `document\binary\QCBOREncode_Finish` — Получить результат кодирования.
- `document\binary\QCBOREncode_FinishGetSize` — Получить размер закодированного CBOR и состояние ошибки.
- `document\binary\QCBOREncode_GetErrorState` — Получить состояние ошибки кодирования.
- `document\binary\QCBOREncode_Init`
- `document\binary\QCBOREncode_Private_AddBuffer`
- `document\binary\QCBOREncode_Private_AddExpMantissa`
- `document\binary\QCBOREncode_Private_AddType7`
- `document\binary\QCBOREncode_Private_AppendCBORHead`
- `document\binary\QCBOREncode_RetrieveOutputStorage` — Получить буфер, переданный в QCBOREncode_Init().
- `document\binary\QCBOREncode_Tell` — Получить текущую границу закодированных данных.
- `document\binary\UsefulOutBuf_AppendData` — Добавить байты в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AppendUsefulBuf` — Добавить `UsefulBuf` в `UsefulOutBuf`.
- `document\binary\UsefulOutBuf_AtStart` — Проверить, добавлены ли данные в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertData` — Вставить буфер данных в UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUsefulBuf` — Вставить байты в UsefulOutBuf.
- `document\binary\apr_base64_encode` — Закодировать текстовую строку в base64.
- `document\binary\apr_base64_encode_len` — Получить длину закодированной строки по длине исходной.
- `document\binary\apr_decode_base16` — Декодировать base16 в текст.
- `document\binary\apr_decode_base32` — Декодировать base32 или base32hex с заполнением или без него в текст.
- `document\binary\apr_decode_base64` — Декодировать base64 или base64url с заполнением или без него в текст.
- `document\binary\apr_encode_base16` — Закодировать текст в base16.
- `document\binary\apr_encode_base32` — Закодировать текст в base32.
- `document\binary\apr_encode_base64` — Закодировать текст в base64.
- `document\binary\apr_pdecode_base16` — Декодировать base16 и вернуть результат из пула.
- `document\binary\apr_pdecode_base32` — Декодировать base32 или base32hex с заполнением или без него в текст и вернуть результат из пула.
- `document\binary\apr_pdecode_base64` — Декодировать base64 или base64url с заполнением или без него в текст и вернуть результат из пула.
- `document\binary\apr_pencode_base16` — Закодировать текст в base16 и вернуть результат из пула.
- `document\binary\apr_pencode_base32` — Закодировать текст в base32 и вернуть результат из пула.
- `document\binary\apr_pencode_base64` — Закодировать текст в base64 и вернуть результат из пула.
- `document\binary\cbor_encode_raw`
- `document\binary\cbor_encoder_create_array`
- `document\binary\cbor_encoder_create_map`
- `document\binary\cbor_encoder_get_buffer_size`
- `document\binary\cbor_encoder_init`
- `document\binary\cbor_encoder_init_writer`
- `document\binary\cmp_write_false`
- `document\binary\cmp_write_fixarray`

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
