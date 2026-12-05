# Дерево документа DOM

Дерево документа DOM — библиотека LibDOM.

[Все группы операторов](../operators.ru.md)

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Документы и структура страницы](document-dom--document.ru.md) | 122 |
| [Узлы и элементы](document-dom--nodes.ru.md) | 153 |
| [Формы и элементы ввода](document-dom--forms.ru.md) | 141 |
| [Таблицы](document-dom--tables.ru.md) | 103 |
| [Ссылки, изображения и встроенные объекты](document-dom--links-media.ru.md) | 197 |

## Содержание

- [Построение дерева из текста](#purpose-parsing)
- [Атрибуты и пространства имён](#purpose-attributes)
- [Строки и коллекции](#purpose-strings)
- [События](#purpose-events)

<a id="purpose-parsing"></a>
## Построение дерева из текста

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1143)
- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1144)
- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1145)
- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1146)
- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1147)
- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1148)
- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1149)
- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1150) — Приостановить или возобновить разбор.
- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1389)
- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1390)
- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1391)
- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1392)

<a id="purpose-attributes"></a>
## Атрибуты и пространства имён

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L229)
- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L230)
- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L233)
- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L239)
- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L240)
- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L243)
- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L244)
- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L247)
- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L250)
- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L251)
- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L252)
- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L253)
- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L254)
- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L257)
- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1207)

<a id="purpose-strings"></a>
## Строки и коллекции

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L611)
- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L612)
- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L613)
- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L614)
- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L615)
- [`document\dom\dom_string_at`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1332)
- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1333)
- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1334)
- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1335)
- [`document\dom\dom_string_concat`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1336)
- [`document\dom\dom_string_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1337)
- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1338)
- [`document\dom\dom_string_data`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1339) — Получить исходные символьные данные `dom_string`.
- [`document\dom\dom_string_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1340)
- [`document\dom\dom_string_hash`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1341)
- [`document\dom\dom_string_index`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1342)
- [`document\dom\dom_string_insert`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1343)
- [`document\dom\dom_string_intern`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1344)
- [`document\dom\dom_string_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1345)
- [`document\dom\dom_string_length`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1346)
- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1347)
- [`document\dom\dom_string_ref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1348)
- [`document\dom\dom_string_replace`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1349)
- [`document\dom\dom_string_rindex`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1350)
- [`document\dom\dom_string_substr`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1351)
- [`document\dom\dom_string_tolower`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1352)
- [`document\dom\dom_string_toupper`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1353)
- [`document\dom\dom_string_unref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1354)
- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1370)
- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1371)
- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1372)
- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1373)
- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1374)
- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1376)
- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1377)
- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1378)
- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L1379)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Пример: `document\dom\dom_string_byte_length`

Строка DOM с ASCII-текстом LMX имеет длину 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libdom\capi_faf6f2a2f9a6c60e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | Живой `dom_string`, успешно созданный из трёх байтов `L,M,X` с явной длиной 3. |

Условия примера:

- Ссылка на строку должна жить до завершения вызова; затем освободите её через `dom_string_unref`. Число байтов отличается от числа символов.

В проверке примера ожидается: `3`.

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx)

<a id="purpose-events"></a>
## События

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L487)
- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L488)
- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L489)
- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L496)
- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L498)
- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L500)
- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L502)
- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L504)
- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L967)
- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx#L976)

[Все группы операторов](../operators.ru.md)
