# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\json`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_jansson.lm3) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_cjson.lm3) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_jsmn.lm3) | Компактная токенизация JSON без выделения памяти. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Получение функций выделения и освобождения памяти через `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm3#L5)

## Содержание

- [Разбор и чтение JSON](#purpose-parsing)
- [Объекты и поля](#purpose-objects)
- [Массивы и элементы](#purpose-arrays)
- [Значения и типы](#purpose-values)
- [Сериализация и запись JSON](#purpose-serialization)
- [Контексты, память и сравнение](#purpose-resources)

<a id="purpose-parsing"></a>
## Разбор и чтение JSON

Jansson и cJSON строят дерево значений. jsmn выдаёт токены со смещениями в исходном тексте; этот текст должен сохраняться при чтении токенов. NCJ обслуживает JSON-представление внутри netCDF.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `input`, `text`, `len`, `buffer_length`, `require_null_terminated`, `return_parse_end`, `js` | Текст JSON и его длина; return_parse_end получает место остановки, require_null_terminated требует конец строки после JSON. Jsmn использует parser и предоставленный массив tokens ёмкости num_tokens. |
| `flags`, `error`, `buffer`, `buflen`, `callback`, `data`, `path` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4867)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4881)
- [`document\json\cJSON_Parse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1786)
- [`document\json\cJSON_ParseWithLength`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1798)
- [`document\json\cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1811)
- [`document\json\cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1826)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/systems_jsmn.lm3#L39)
- [`document\json\json_load_callback`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1317)
- [`document\json\json_load_file`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1332)
- [`document\json\json_loadb`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1346)
- [`document\json\json_loadf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1361)
- [`document\json\json_loadfd`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1375)
- [`document\json\json_loads`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1389)

<a id="example-capi_b68087f984a35ebb"></a>
### Пример: `document\json\jsmn_parse`

Токенизация семибайтового объекта JSON {"a":1}: ожидаются токены объекта, ключа и примитива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_jsmn\capi_b68087f984a35ebb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_parser` | `jsmn_parser`, только что инициализированный через `jsmn_init`. |
| `arg_js` | Доступный для чтения буфер ровно с семью UTF-8-байтами `{"a":1}`. |
| `arg_len` | `7` — Число входных байтов без завершающего NUL. |
| `arg_tokens` | Допустимый доступный для записи массив не менее чем из трёх `jsmntok_t` с размещением полей выбранного профиля `JSMN_PARENT_LINKS`. |
| `arg_num_tokens` | `3` — Ёмкость массива токенов. |

Условия примера:

- Парсер не выделяет и не копирует текст. Исходные байты и массив токенов должны оставаться живыми, пока потребители используют смещения начала и конца токенов.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L71) · [Тест на LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L133)

<a id="purpose-objects"></a>
## Объекты и поля

Объект связывает строковые ключи со значениями. В cJSON AddItem передаёт контейнеру владение узлом, а AddItemReference добавляет ссылку. В Jansson варианты с _new принимают владение ссылкой, а lookup обычно возвращает заимствованную ссылку.

### Создание и заполнение объекта

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `name`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `number`, `boolean`, `raw` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L995)
- [`document\json\cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1019)
- [`document\json\cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1032)
- [`document\json\cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1046)
- [`document\json\cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1072)
- [`document\json\cJSON_AddItemToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1099)
- [`document\json\cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1113)
- [`document\json\cJSON_AddNullToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1127)
- [`document\json\cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1140)
- [`document\json\cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1154)
- [`document\json\cJSON_AddRawToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1167)
- [`document\json\cJSON_AddStringToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1181)
- [`document\json\cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1195)
- [`document\json\cJSON_CreateObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1330)
- [`document\json\cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1341)
- [`document\json\cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1438)
- [`document\json\cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1477)
- [`document\json\cJSON_IsObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1726)
- [`document\json\cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1907)
- [`document\json\json_object`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1426)
- [`document\json\json_object_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1617)
- [`document\json\json_object_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1631)
- [`document\json\json_object_set_new_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1645)
- [`document\json\json_object_set_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1659)
- [`document\json\json_object_setn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1673)
- [`document\json\json_object_setn_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1688)
- [`document\json\json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1703)
- [`document\json\json_object_setn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1718)
- [`document\json\json_object_update`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1745)
- [`document\json\json_object_update_existing`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1758)
- [`document\json\json_object_update_existing_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1771)
- [`document\json\json_object_update_missing`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1784)
- [`document\json\json_object_update_missing_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1797)
- [`document\json\json_object_update_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1810)
- [`document\json\json_object_update_recursive`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1823)

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSON_GetObjectItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1577)
- [`document\json\cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1590)
- [`document\json\cJSON_HasObjectItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1615)
- [`document\json\json_object_get`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1476)
- [`document\json\json_object_getn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1489)
- [`document\json\json_object_iter`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1503)
- [`document\json\json_object_iter_at`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1515)
- [`document\json\json_object_iter_key`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1528)
- [`document\json\json_object_iter_key_len`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1540)
- [`document\json\json_object_iter_next`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1552)
- [`document\json\json_object_iter_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1565)
- [`document\json\json_object_iter_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1579)
- [`document\json\json_object_iter_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1593)
- [`document\json\json_object_key_to_iter`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1605)
- [`document\json\json_object_size`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1733)

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/systems_cjson.lm3#L878)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1007)
- [`document\json\cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1451)
- [`document\json\cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1490)
- [`document\json\cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1921)
- [`document\json\json_object_clear`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1437)
- [`document\json\json_object_del`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1449)
- [`document\json\json_object_deln`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1462)
- [`document\json\json_object_seed`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L884)

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L837)
- [`document\json\cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1059)
- [`document\json\cJSON_AddItemToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1086)
- [`document\json\cJSON_CreateArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1222)
- [`document\json\cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1233)
- [`document\json\cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1257)
- [`document\json\cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1281)
- [`document\json\cJSON_CreateIntArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1294)
- [`document\json\cJSON_CreateStringArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1377)
- [`document\json\cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1425)
- [`document\json\cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1464)
- [`document\json\cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1503)
- [`document\json\cJSON_GetArrayItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1529)
- [`document\json\cJSON_GetArraySize`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1542)
- [`document\json\cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1640)
- [`document\json\cJSON_IsArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1654)
- [`document\json\cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1893)
- [`document\json\cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1935)
- [`document\json\json_array`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L904)
- [`document\json\json_array_append`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L915)
- [`document\json\json_array_append_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L928)
- [`document\json\json_array_clear`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L941)
- [`document\json\json_array_extend`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L953)
- [`document\json\json_array_get`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L966)
- [`document\json\json_array_insert`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L979)
- [`document\json\json_array_insert_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L993)
- [`document\json\json_array_remove`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1007)
- [`document\json\json_array_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1020)
- [`document\json\json_array_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1034)
- [`document\json\json_array_size`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1048)

<a id="example-capi_7996a557560719f4"></a>
### Пример: `document\json\cJSON_GetArraySize`

Разбор [1,2,3] и подсчёт трёх дочерних элементов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_cjson\capi_7996a557560719f4(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_array` | Ненулевой массив `cJSON`, полученный успешным разбором полного JSON-текста `[1,2,3]`. |

Условия примера:

- Перед запросом пример проверяет успешность разбора и тип array.
- Корень владеет дочерними элементами массива. После возврата метода чтения один раз удалите корень через `cJSON_Delete`; его дочерние элементы отдельно не удаляются.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L66)

<a id="purpose-values"></a>
## Значения и типы

JSON различает числа, строки, логические значения и null. Для чтения сначала проверяют тип; строковая длина относится к данным строки, а не к её записи с кавычками.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `item`, `object`, `json` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4635)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4675)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4797)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4824)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4838)
- [`document\json\cJSON_CreateBool`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1245)
- [`document\json\cJSON_CreateFalse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1270)
- [`document\json\cJSON_CreateNull`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1307)
- [`document\json\cJSON_CreateNumber`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1318)
- [`document\json\cJSON_CreateString`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1365)
- [`document\json\cJSON_CreateStringReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1390)
- [`document\json\cJSON_CreateTrue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1402)
- [`document\json\cJSON_GetNumberValue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1565)
- [`document\json\cJSON_GetStringValue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1603)
- [`document\json\cJSON_IsBool`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1666)
- [`document\json\cJSON_IsFalse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1678)
- [`document\json\cJSON_IsInvalid`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1690)
- [`document\json\cJSON_IsNull`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1702)
- [`document\json\cJSON_IsNumber`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1714)
- [`document\json\cJSON_IsRaw`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1738)
- [`document\json\cJSON_IsString`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1750)
- [`document\json\cJSON_IsTrue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1762)
- [`document\json\cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1949)
- [`document\json\cJSON_SetValuestring`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1962)
- [`document\json\json_false`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1230)
- [`document\json\json_integer`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1280)
- [`document\json\json_integer_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1292)
- [`document\json\json_integer_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1305)
- [`document\json\json_null`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1403)
- [`document\json\json_number_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1414)
- [`document\json\json_real`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1864)
- [`document\json\json_real_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1876)
- [`document\json\json_real_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1889)
- [`document\json\json_string`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1941)
- [`document\json\json_string_length`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1953)
- [`document\json\json_string_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1965)
- [`document\json\json_string_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1977)
- [`document\json\json_string_set_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1990)
- [`document\json\json_string_setn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2003)
- [`document\json\json_string_setn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2017)
- [`document\json\json_string_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2031)
- [`document\json\json_stringn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2043)
- [`document\json\json_stringn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2056)
- [`document\json\json_true`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2069)

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4755)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4853)
- [`document\json\cJSON_Print`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1840)
- [`document\json\cJSON_PrintBuffered`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1852)
- [`document\json\cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1866)
- [`document\json\cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1881)
- [`document\json\json_dump_callback`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1120)
- [`document\json\json_dump_file`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1135)
- [`document\json\json_dumpb`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1149)
- [`document\json\json_dumpf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1164)
- [`document\json\json_dumpfd`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1178)
- [`document\json\json_dumps`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1192)
- [`document\json\json_sprintf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1928)
- [`document\json\json_vsprintf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2125)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4921)

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4649)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4662)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4689)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4702)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4716)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4730)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4743)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4769)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4783)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4811)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4896)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4908)

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/systems_cjson.lm3#L852)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L865)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/systems_cjson.lm3#L891)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L904)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/systems_cjson.lm3#L917)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L930)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/systems_cjson.lm3#L969)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L982)
- [`document\json\cJSON_Compare`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1208)
- [`document\json\cJSON_Duplicate`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1516)
- [`document\json\json_copy`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1060)
- [`document\json\json_deep_copy`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1096)
- [`document\json\json_equal`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1205)

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L943)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L956)
- [`document\json\cJSON_CreateRaw`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1353)
- [`document\json\cJSON_Delete`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1413)
- [`document\json\cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1554)
- [`document\json\cJSON_InitHooks`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1628)
- [`document\json\cJSON_Minify`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1774)
- [`document\json\cJSON_Version`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1975)
- [`document\json\cJSON_free`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1986)
- [`document\json\cJSON_malloc`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1998)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L874)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L893)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/systems_jsmn.lm3#L27) — Создать парсер JSON на массиве токенов.
- [`document\json\json_decref`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1072)
- [`document\json\json_decrefp`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1084)
- [`document\json\json_delete`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1108)
- [`document\json\json_error_code`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1218)
- [`document\json\json_get_alloc_funcs`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1241)
- [`document\json\json_get_alloc_funcs2`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1254)
- [`document\json\json_incref`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1268)
- [`document\json\json_pack`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1836)
- [`document\json\json_pack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1849)
- [`document\json\json_set_alloc_funcs`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1901)
- [`document\json\json_set_alloc_funcs2`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1914)
- [`document\json\json_unpack`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2080)
- [`document\json\json_unpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2094)
- [`document\json\json_vpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2110)
- [`document\json\json_vunpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2138)

<a id="example-capi_49f65f3906c14e7d"></a>
#### Пример: `document\json\jansson_version_cmp`

Сравнение версии Jansson с 2.15.1.

```lmx
Examples:
    usage:
        int: major 2
        int: minor 15
        int: micro 1
        return: int
        run:
            return: C99Direct_capi_49f65f3906c14e7d\invoke(major := major; minor := minor; micro := micro)
```

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L59)

Проверки в справке охватывают следующие входные значения:

| Аргументы | Результат |
| --- | --- |
| `major := 2, minor := 15, micro := 1` | `0` |
| `major := 2, minor := 15, micro := 0` | `1` |

[Все группы операторов](../operators.ru.md)
