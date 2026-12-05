# Дерево документа DOM

Дерево документа DOM — библиотека LibDOM.

[Все группы операторов](../operators.ru.md)

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

Потоковый парсер получает порции HTML или XML и строит DOM-документ. После последней порции сообщают о завершении; документ и контекст парсера имеют отдельное время жизни.

- `document\dom\dom_hubbub_fragment_parser_create`
- `document\dom\dom_hubbub_parser_completed`
- `document\dom\dom_hubbub_parser_create`
- `document\dom\dom_hubbub_parser_destroy`
- `document\dom\dom_hubbub_parser_get_encoding`
- `document\dom\dom_hubbub_parser_insert_chunk`
- `document\dom\dom_hubbub_parser_parse_chunk`
- `document\dom\dom_hubbub_parser_pause` — Приостановить или возобновить разбор.
- `document\dom\dom_xml_parser_completed`
- `document\dom\dom_xml_parser_create`
- `document\dom\dom_xml_parser_destroy`
- `document\dom\dom_xml_parser_parse_chunk`

<a id="purpose-attributes"></a>
## Атрибуты и пространства имён

Атрибут имеет имя, значение и связь с элементом. Запросы пространства имён и типа относятся к атрибуту; списки токенов представляют значения вроде набора классов.

- `document\dom\dom_attr_get_bool`
- `document\dom\dom_attr_get_integer`
- `document\dom\dom_attr_get_name`
- `document\dom\dom_attr_get_schema_type_info`
- `document\dom\dom_attr_get_short`
- `document\dom\dom_attr_get_specified`
- `document\dom\dom_attr_get_type`
- `document\dom\dom_attr_get_value`
- `document\dom\dom_attr_is_id`
- `document\dom\dom_attr_mark_readonly`
- `document\dom\dom_attr_set_bool`
- `document\dom\dom_attr_set_integer`
- `document\dom\dom_attr_set_short`
- `document\dom\dom_attr_set_value`
- `document\dom\dom_namespace_finalise`

<a id="purpose-strings"></a>
## Строки и коллекции

Строка DOM хранит байты и использует счётчик ссылок. Коллекция предоставляет элементы по индексу или имени; длина строки и длина коллекции измеряют разные сущности.

- `document\dom\dom_html_collection_get_length`
- `document\dom\dom_html_collection_item`
- `document\dom\dom_html_collection_named_item`
- `document\dom\dom_html_collection_ref`
- `document\dom\dom_html_collection_unref`
- `document\dom\dom_string_at`
- `document\dom\dom_string_byte_length`
- `document\dom\dom_string_caseless_isequal`
- `document\dom\dom_string_caseless_lwc_isequal`
- `document\dom\dom_string_concat`
- `document\dom\dom_string_create`
- `document\dom\dom_string_create_interned`
- `document\dom\dom_string_data` — Получить исходные символьные данные `dom_string`.
- `document\dom\dom_string_destroy`
- `document\dom\dom_string_hash`
- `document\dom\dom_string_index`
- `document\dom\dom_string_insert`
- `document\dom\dom_string_intern`
- `document\dom\dom_string_isequal`
- `document\dom\dom_string_length`
- `document\dom\dom_string_lwc_isequal`
- `document\dom\dom_string_ref`
- `document\dom\dom_string_replace`
- `document\dom\dom_string_rindex`
- `document\dom\dom_string_substr`
- `document\dom\dom_string_tolower`
- `document\dom\dom_string_toupper`
- `document\dom\dom_string_unref`
- `document\dom\dom_tokenlist_add`
- `document\dom\dom_tokenlist_contains`
- `document\dom\dom_tokenlist_create`
- `document\dom\dom_tokenlist_get_length`
- `document\dom\dom_tokenlist_get_value`
- `document\dom\dom_tokenlist_ref`
- `document\dom\dom_tokenlist_remove`
- `document\dom\dom_tokenlist_set_value`
- `document\dom\dom_tokenlist_unref`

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

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L61)

<a id="purpose-events"></a>
## События

Listener хранит обработчик события. Его регистрируют на target с типом события, затем могут удалить; отправка события запускает обработку по правилам DOM.

- `document\dom\dom_event_listener_create`
- `document\dom\dom_event_listener_ref`
- `document\dom\dom_event_listener_unref`
- `document\dom\dom_event_target_add_event_listener`
- `document\dom\dom_event_target_add_event_listener_ns`
- `document\dom\dom_event_target_dispatch_event`
- `document\dom\dom_event_target_remove_event_listener`
- `document\dom\dom_event_target_remove_event_listener_ns`
- `document\dom\dom_html_script_element_get_event`
- `document\dom\dom_html_script_element_set_event`

[Все группы операторов](../operators.ru.md)
