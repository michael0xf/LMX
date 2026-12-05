# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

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

- `document\json\NCJparse`
- `document\json\NCJparsen`
- `document\json\cJSON_Parse`
- `document\json\cJSON_ParseWithLength`
- `document\json\cJSON_ParseWithLengthOpts`
- `document\json\cJSON_ParseWithOpts`
- `document\json\jsmn_parse`
- `document\json\json_load_callback`
- `document\json\json_load_file`
- `document\json\json_loadb`
- `document\json\json_loadf`
- `document\json\json_loadfd`
- `document\json\json_loads`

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

- `document\json\cJSONUtils_SortObject`
- `document\json\cJSON_AddArrayToObject`
- `document\json\cJSON_AddBoolToObject`
- `document\json\cJSON_AddFalseToObject`
- `document\json\cJSON_AddItemReferenceToObject`
- `document\json\cJSON_AddItemToObject`
- `document\json\cJSON_AddItemToObjectCS`
- `document\json\cJSON_AddNullToObject`
- `document\json\cJSON_AddNumberToObject`
- `document\json\cJSON_AddObjectToObject`
- `document\json\cJSON_AddRawToObject`
- `document\json\cJSON_AddStringToObject`
- `document\json\cJSON_AddTrueToObject`
- `document\json\cJSON_CreateObject`
- `document\json\cJSON_CreateObjectReference`
- `document\json\cJSON_DeleteItemFromObject`
- `document\json\cJSON_DetachItemFromObject`
- `document\json\cJSON_IsObject`
- `document\json\cJSON_ReplaceItemInObject`
- `document\json\json_object`
- `document\json\json_object_set`
- `document\json\json_object_set_new`
- `document\json\json_object_set_new_nocheck`
- `document\json\json_object_set_nocheck`
- `document\json\json_object_setn`
- `document\json\json_object_setn_new`
- `document\json\json_object_setn_new_nocheck`
- `document\json\json_object_setn_nocheck`
- `document\json\json_object_update`
- `document\json\json_object_update_existing`
- `document\json\json_object_update_existing_new`
- `document\json\json_object_update_missing`
- `document\json\json_object_update_missing_new`
- `document\json\json_object_update_new`
- `document\json\json_object_update_recursive`

### Поиск и обход полей

- `document\json\cJSON_GetObjectItem`
- `document\json\cJSON_GetObjectItemCaseSensitive`
- `document\json\cJSON_HasObjectItem`
- `document\json\json_object_get`
- `document\json\json_object_getn`
- `document\json\json_object_iter`
- `document\json\json_object_iter_at`
- `document\json\json_object_iter_key`
- `document\json\json_object_iter_key_len`
- `document\json\json_object_iter_next`
- `document\json\json_object_iter_set`
- `document\json\json_object_iter_set_new`
- `document\json\json_object_iter_value`
- `document\json\json_object_key_to_iter`
- `document\json\json_object_size`

### Изменение, извлечение и удаление

- `document\json\cJSONUtils_FindPointerFromObjectTo`
- `document\json\cJSONUtils_SortObjectCaseSensitive`
- `document\json\cJSON_DeleteItemFromObjectCaseSensitive`
- `document\json\cJSON_DetachItemFromObjectCaseSensitive`
- `document\json\cJSON_ReplaceItemInObjectCaseSensitive`
- `document\json\json_object_clear`
- `document\json\json_object_del`
- `document\json\json_object_deln`
- `document\json\json_object_seed`

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

- `document\json\cJSONUtils_AddPatchToArray`
- `document\json\cJSON_AddItemReferenceToArray`
- `document\json\cJSON_AddItemToArray`
- `document\json\cJSON_CreateArray`
- `document\json\cJSON_CreateArrayReference`
- `document\json\cJSON_CreateDoubleArray`
- `document\json\cJSON_CreateFloatArray`
- `document\json\cJSON_CreateIntArray`
- `document\json\cJSON_CreateStringArray`
- `document\json\cJSON_DeleteItemFromArray`
- `document\json\cJSON_DetachItemFromArray`
- `document\json\cJSON_DetachItemViaPointer`
- `document\json\cJSON_GetArrayItem`
- `document\json\cJSON_GetArraySize`
- `document\json\cJSON_InsertItemInArray`
- `document\json\cJSON_IsArray`
- `document\json\cJSON_ReplaceItemInArray`
- `document\json\cJSON_ReplaceItemViaPointer`
- `document\json\json_array`
- `document\json\json_array_append`
- `document\json\json_array_append_new`
- `document\json\json_array_clear`
- `document\json\json_array_extend`
- `document\json\json_array_get`
- `document\json\json_array_insert`
- `document\json\json_array_insert_new`
- `document\json\json_array_remove`
- `document\json\json_array_set`
- `document\json\json_array_set_new`
- `document\json\json_array_size`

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

- `document\json\NCJaddstring`
- `document\json\NCJappendstring`
- `document\json\NCJinsertstring`
- `document\json\NCJnewstring`
- `document\json\NCJnewstringn`
- `document\json\cJSON_CreateBool`
- `document\json\cJSON_CreateFalse`
- `document\json\cJSON_CreateNull`
- `document\json\cJSON_CreateNumber`
- `document\json\cJSON_CreateString`
- `document\json\cJSON_CreateStringReference`
- `document\json\cJSON_CreateTrue`
- `document\json\cJSON_GetNumberValue`
- `document\json\cJSON_GetStringValue`
- `document\json\cJSON_IsBool`
- `document\json\cJSON_IsFalse`
- `document\json\cJSON_IsInvalid`
- `document\json\cJSON_IsNull`
- `document\json\cJSON_IsNumber`
- `document\json\cJSON_IsRaw`
- `document\json\cJSON_IsString`
- `document\json\cJSON_IsTrue`
- `document\json\cJSON_SetNumberHelper`
- `document\json\cJSON_SetValuestring`
- `document\json\json_false`
- `document\json\json_integer`
- `document\json\json_integer_set`
- `document\json\json_integer_value`
- `document\json\json_null`
- `document\json\json_number_value`
- `document\json\json_real`
- `document\json\json_real_set`
- `document\json\json_real_value`
- `document\json\json_string`
- `document\json\json_string_length`
- `document\json\json_string_nocheck`
- `document\json\json_string_set`
- `document\json\json_string_set_nocheck`
- `document\json\json_string_setn`
- `document\json\json_string_setn_nocheck`
- `document\json\json_string_value`
- `document\json\json_stringn`
- `document\json\json_stringn_nocheck`
- `document\json\json_true`

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

- `document\json\NCJdump`
- `document\json\NCJoverwrite`
- `document\json\cJSON_Print`
- `document\json\cJSON_PrintBuffered`
- `document\json\cJSON_PrintPreallocated`
- `document\json\cJSON_PrintUnformatted`
- `document\json\json_dump_callback`
- `document\json\json_dump_file`
- `document\json\json_dumpb`
- `document\json\json_dumpf`
- `document\json\json_dumpfd`
- `document\json\json_dumps`
- `document\json\json_sprintf`
- `document\json\json_vsprintf`
- `document\json\NCJunparse`

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

- `document\json\NCJappend`
- `document\json\NCJappendint`
- `document\json\NCJclone`
- `document\json\NCJcvt`
- `document\json\NCJdictget`
- `document\json\NCJdictlookup`
- `document\json\NCJdictsort`
- `document\json\NCJinsert`
- `document\json\NCJinsertint`
- `document\json\NCJnew`
- `document\json\NCJreclaim`
- `document\json\NCJtotext`

### Сравнение, копирование и JSON Patch

- `document\json\cJSONUtils_ApplyPatches`
- `document\json\cJSONUtils_ApplyPatchesCaseSensitive`
- `document\json\cJSONUtils_GenerateMergePatch`
- `document\json\cJSONUtils_GenerateMergePatchCaseSensitive`
- `document\json\cJSONUtils_GeneratePatches`
- `document\json\cJSONUtils_GeneratePatchesCaseSensitive`
- `document\json\cJSONUtils_MergePatch`
- `document\json\cJSONUtils_MergePatchCaseSensitive`
- `document\json\cJSON_Compare`
- `document\json\cJSON_Duplicate`
- `document\json\json_copy`
- `document\json\json_deep_copy`
- `document\json\json_equal`

### Память, владение и сведения о версии

- `document\json\cJSONUtils_GetPointer`
- `document\json\cJSONUtils_GetPointerCaseSensitive`
- `document\json\cJSON_CreateRaw`
- `document\json\cJSON_Delete`
- `document\json\cJSON_GetErrorPtr`
- `document\json\cJSON_InitHooks`
- `document\json\cJSON_Minify`
- `document\json\cJSON_Version`
- `document\json\cJSON_free`
- `document\json\cJSON_malloc`
- `document\json\jansson_version_cmp`
- `document\json\jansson_version_str`
- `document\json\jsmn_init` — Создать парсер JSON на массиве токенов.
- `document\json\json_decref`
- `document\json\json_decrefp`
- `document\json\json_delete`
- `document\json\json_error_code`
- `document\json\json_get_alloc_funcs`
- `document\json\json_get_alloc_funcs2`
- `document\json\json_incref`
- `document\json\json_pack`
- `document\json\json_pack_ex`
- `document\json\json_set_alloc_funcs`
- `document\json\json_set_alloc_funcs2`
- `document\json\json_unpack`
- `document\json\json_unpack_ex`
- `document\json\json_vpack_ex`
- `document\json\json_vunpack_ex`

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
