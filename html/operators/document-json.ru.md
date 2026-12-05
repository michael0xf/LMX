# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\json`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L69502) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L71239) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L67976) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L71190) | Компактная токенизация JSON без выделения памяти. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Получение функций выделения и освобождения памяти через `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L4)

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L71384)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L71398)
- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L68701)
- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L68183)
- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L68197)
- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L68157)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L71200)
- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L69535)
- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L69868)
- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L69910)
- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L69851)
- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L69521)
- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L69856)

<a id="example-capi_b68087f984a35ebb"></a>
### Пример: `document\json\jsmn_parse`

Токенизация семибайтового объекта JSON {"a":1}: ожидаются токены объекта, ключа и примитива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\json\jsmn\prepared\jsmn_parse(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L73) · [Тест на LMX](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L134)

<a id="purpose-objects"></a>
## Объекты и поля

Объект связывает строковые ключи со значениями. В cJSON AddItem передаёт контейнеру владение узлом, а AddItemReference добавляет ссылку. В Jansson варианты с _new принимают владение ссылкой, а lookup обычно возвращает заимствованную ссылку.

### Создание и заполнение объекта

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `name`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `number`, `boolean`, `raw` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L68428)
- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L68449)
- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L68145)
- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L68454)
- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L68578)
- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L68583)
- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L68588)
- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L68459)
- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L68120)
- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L68464)
- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L68481)
- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L68493)
- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L68469)
- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L68222)
- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L68292)
- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L68536)
- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L68546)
- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L68383)
- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L68600)
- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L69940)
- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L70207)
- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L70212)
- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70217)
- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70222)
- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L69719)
- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L69724)
- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69729)
- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69734)
- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L70233)
- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L70238)
- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L70243)
- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L70248)
- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L70253)
- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L70258)
- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L70263)

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L68556)
- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68561)
- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L68566)
- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L70190)
- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L69658)
- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L70141)
- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L70195)
- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L70053)
- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L70058)
- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L70157)
- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L70169)
- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L70174)
- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L70063)
- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L70103)
- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L70146)

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L68616)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68433)
- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68541)
- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68551)
- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68605)
- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L70136)
- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L70185)
- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L69653)
- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L71034)

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L68277)
- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L68259)
- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L68264)
- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L68207)
- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L68287)
- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L68055)
- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L68060)
- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L68065)
- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L68076)
- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L68028)
- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L68033)
- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L68638)
- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L68017)
- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L68248)
- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L68102)
- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L68353)
- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L68107)
- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L68650)
- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L69920)
- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L70018)
- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L70023)
- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L69991)
- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L70007)
- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L69772)
- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L69817)
- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L69834)
- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L69777)
- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L69822)
- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L69839)
- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L69996)

<a id="example-capi_7996a557560719f4"></a>
### Пример: `document\json\GetArraySize`

Разбор [1,2,3] и подсчёт трёх дочерних элементов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\json\cjson\prepared\GetArraySize(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_array` | Ненулевой массив `cJSON`, полученный успешным разбором полного JSON-текста `[1,2,3]`. |

Условия примера:

- Перед запросом пример проверяет успешность разбора и тип array.
- Корень владеет дочерними элементами массива. После возврата метода чтения один раз удалите корень через `cJSON_Delete`; его дочерние элементы отдельно не удаляются.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L67)

<a id="purpose-values"></a>
## Значения и типы

JSON различает числа, строки, логические значения и null. Для чтения сначала проверяют тип; строковая длина относится к данным строки, а не к её записи с кавычками.

| Аргументы | Назначение и использование |
| --- | --- |
| `value`, `item`, `object`, `json` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L71286)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L71298)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L71477)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L71259)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L71273)
- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L67993)
- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L68212)
- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L68217)
- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L67982)
- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L68670)
- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L68675)
- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L68227)
- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L68343)
- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L68348)
- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L68358)
- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L68363)
- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L68368)
- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L68373)
- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L68378)
- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L68388)
- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L68393)
- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L68398)
- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L68005)
- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L68627)
- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L69925)
- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L69980)
- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L69603)
- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L70043)
- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L69935)
- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L70093)
- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L69508)
- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L69564)
- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L70273)
- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L70324)
- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L70283)
- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70329)
- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L70299)
- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70304)
- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L69670)
- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69675)
- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L70288)
- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L69799)
- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69804)
- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L69945)

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L71360)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L71482)
- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L68403)
- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L68089)
- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L68171)
- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L68408)
- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L69591)
- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L69641)
- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L69748)
- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L69629)
- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L69577)
- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L69788)
- [`document\json\sprintf`](../../docs/core_catalog/bindings/document.lm2#L69552)
- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L69760)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L71372)

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L71493)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L71322)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L71453)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L71310)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L71422)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L71410)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L71432)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L71465)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L71335)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L71246)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L71442)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L71347)

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L68504)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68509)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L68303)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68308)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L68313)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68318)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L68686)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68691)
- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L68133)
- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L68044)
- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L70314)
- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L70319)
- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L70340)

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L68520)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68525)
- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L68660)
- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L68338)
- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L68232)
- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L68328)
- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L68418)
- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L68237)
- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L68438)
- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L68712)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L70352)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L69930)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L71211) — Создать парсер JSON на массиве токенов.
- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L70073)
- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L70078)
- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L70083)
- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L70033)
- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L70114)
- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L70126)
- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L70088)
- [`document\json\pack`](../../docs/core_catalog/bindings/document.lm2#L69547)
- [`document\json\pack_ex`](../../docs/core_catalog/bindings/document.lm2#L69882)
- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L69957)
- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L69969)
- [`document\json\unpack`](../../docs/core_catalog/bindings/document.lm2#L69616)
- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69705)
- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69896)
- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69690)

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
            return: document\json\jansson_version_cmp(major := major; minor := minor; micro := micro)
```

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L61)

Проверки в справке охватывают следующие входные значения:

| Аргументы | Результат |
| --- | --- |
| `major := 2, minor := 15, micro := 1` | `0` |
| `major := 2, minor := 15, micro := 0` | `1` |

[Все группы операторов](../operators.ru.md)
