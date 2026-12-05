# Данные JSON

Данные JSON — библиотеки cJSON, Jansson, jsmn и netCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\json`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Jansson | [Справка](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L76936) | Разбор, построение и сериализация JSON со счётчиком ссылок. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L78871) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| cJSON | [Справка](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L75226) | Разбор и построение JSON через дерево узлов cJSON с явным владением. |
| jsmn | [Справка](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L78818) | Компактная токенизация JSON без выделения памяти. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Получение функций выделения и освобождения памяти через `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L5)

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L79454)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L79455)
- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L79459)
- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L79460)
- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L79461)
- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L79462)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L79524)
- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L79525)
- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L79526)
- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L79527)
- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L79528)
- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L79529)
- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L79530)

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

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L79498)
- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L79376)
- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L79377)
- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L79378)
- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L79380)
- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L79382)
- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L79383)
- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L79384)
- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L79385)
- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L79386)
- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L79387)
- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L79388)
- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L79389)
- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L79400)
- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L79401)
- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L79409)
- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L79412)
- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L79432)
- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L79468)
- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L79534)
- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L79550)
- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L79551)
- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79552)
- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79553)
- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L79554)
- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L79555)
- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79556)
- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79557)
- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L79559)
- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L79560)
- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L79561)
- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L79562)
- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L79563)
- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L79564)
- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L79565)

### Поиск и обход полей

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `iter`, `key`, `string`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L79420)
- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79421)
- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L79423)
- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L79538)
- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L79539)
- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L79540)
- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L79541)
- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L79542)
- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L79543)
- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L79544)
- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L79545)
- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L79546)
- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L79547)
- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L79548)
- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L79558)

### Изменение, извлечение и удаление

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `newitem`, `target` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `string`, `key`, `key_len` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L79489)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79499)
- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79410)
- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79413)
- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79469)
- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L79535)
- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L79536)
- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L79537)
- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L79549)

<a id="purpose-arrays"></a>
## Массивы и элементы

Массив хранит упорядоченные значения. Индекс выбирает элемент, размер считает элементы; добавление, замена, извлечение и удаление различаются тем, что происходит с владением узлом.

| Аргументы | Назначение и использование |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `index`, `which`, `count`, `ind` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `numbers`, `strings` | Скалярное значение, исходный текст или массив значений для создания JSON. Sort в NCJ обозначает разновидность JSON-узла. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L79486)
- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L79379)
- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L79381)
- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L79391)
- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L79392)
- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L79394)
- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L79396)
- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L79397)
- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L79404)
- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L79408)
- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L79411)
- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L79414)
- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L79416)
- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L79417)
- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L79425)
- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L79426)
- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L79467)
- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L79470)
- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L79474)
- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L79475)
- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L79476)
- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L79477)
- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L79478)
- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L79479)
- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L79480)
- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L79481)
- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L79482)
- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L79483)
- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L79484)
- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L79485)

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

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L79437)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L79440)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L79449)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L79451)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L79452)
- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L79393)
- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L79395)
- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L79398)
- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L79399)
- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L79403)
- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L79405)
- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L79406)
- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L79419)
- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L79422)
- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L79427)
- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L79428)
- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L79429)
- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L79430)
- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L79431)
- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L79433)
- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L79434)
- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L79435)
- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L79471)
- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L79472)
- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L79513)
- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L79518)
- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L79519)
- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L79520)
- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L79532)
- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L79533)
- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L79568)
- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L79569)
- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L79570)
- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L79574)
- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L79575)
- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79576)
- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L79577)
- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79578)
- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L79579)
- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79580)
- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L79581)
- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L79582)
- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79583)
- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L79584)

<a id="purpose-serialization"></a>
## Сериализация и запись JSON

Сериализация преобразует дерево в текст JSON. Результат может быть новым буфером, записью в предоставленный буфер или последовательностью вызовов обработчика вывода.

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `item`, `object`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Режим разбора/вывода, диагностическая ошибка и текстовый буфер либо callback. Jansson callback получает пользовательское data; output/textp получает выделенный текст там, где это предусмотрено. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L79446)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L79453)
- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L79463)
- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L79464)
- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L79465)
- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L79466)
- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L79505)
- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L79506)
- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L79507)
- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L79508)
- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L79509)
- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L79510)
- [`document\json\sprintf`](../../docs/core_catalog/bindings/document.lm2#L79573)
- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L79588)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L79458)

<a id="purpose-resources"></a>
## Контексты, память и сравнение

Копирование, сравнение и освобождение работают с объектами конкретной библиотеки. Настройки аллокаторов задают происхождение памяти; NCJ, cJSON и Jansson сохраняют собственные правила владения.

### Вспомогательные JSON-значения netCDF

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `json`, `value` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `key`, `n` | Ключ объекта с длиной либо индекс/число элементов массива. Iter хранит текущую позицию обхода полей. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | Значение NCJ, ключ словаря и места для полученного узла/копии/вида. Копирование возвращает независимое представление через clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L79438)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L79439)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L79441)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L79442)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L79443)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L79444)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L79445)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L79447)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L79448)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L79450)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L79456)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L79457)

### Сравнение, копирование и JSON Patch

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `value`, `target`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Исходный/целевой документ, JSON Patch либо два значения для сравнения. Recurse выбирает глубокую копию; case_sensitive задаёт сравнение ключей cJSON. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L79487)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79488)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L79490)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79491)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L79492)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79493)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L79496)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79497)
- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L79390)
- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L79415)
- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L79500)
- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L79503)
- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L79511)

### Память, владение и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `json`, `object`, `item` | JSON-значение или контейнер, с которым работает метод. Add/replace получает новый узел, get возвращает доступ к существующему, detach отделяет его от контейнера. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Согласованные аллокаторы и выделенная память, format-описание pack/unpack либо тройка версии для сравнения. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L79494)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79495)
- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L79402)
- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L79407)
- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L79418)
- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L79424)
- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L79436)
- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L79473)
- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L79514)
- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L79531)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L79521)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L79522)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L79523) — Создать парсер JSON на массиве токенов.
- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L79501)
- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L79502)
- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L79504)
- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L79512)
- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L79515)
- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L79516)
- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L79517)
- [`document\json\pack`](../../docs/core_catalog/bindings/document.lm2#L79566)
- [`document\json\pack_ex`](../../docs/core_catalog/bindings/document.lm2#L79567)
- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L79571)
- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L79572)
- [`document\json\unpack`](../../docs/core_catalog/bindings/document.lm2#L79585)
- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79586)
- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79587)
- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79589)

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
