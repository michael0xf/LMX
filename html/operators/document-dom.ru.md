# Дерево документа DOM

Дерево документа DOM — библиотека LibDOM.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L35255) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `document` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `parser`, `data`, `params`, `len`, `source`, `length`, `fragment`, `pause` | Парсер и порция входного текста с длиной в байтах; params/enc задают настройки и кодировку, fragment выбирает создание фрагмента документа. |

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L50821)
- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L50822)
- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L50823)
- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L50824)
- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L50825)
- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L50826)
- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L50827)
- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L50828) — Приостановить или возобновить разбор.
- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L50916)
- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L50917)
- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L50918)
- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L50919)

<a id="purpose-attributes"></a>
## Атрибуты и пространства имён

Атрибут имеет имя, значение и связь с элементом. Запросы пространства имён и типа относятся к атрибуту; списки токенов представляют значения вроде набора классов.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L50133)
- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L50134)
- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L50135)
- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L50137)
- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L50138)
- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L50139)
- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L50140)
- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L50141)
- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L50142)
- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L50143)
- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L50144)
- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L50145)
- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L50146)
- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L50147)
- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L50836)

<a id="purpose-strings"></a>
## Строки и коллекции

Строка DOM хранит байты и использует счётчик ссылок. Коллекция предоставляет элементы по индексу или имени; длина строки и длина коллекции измеряют разные сущности.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `ele`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `result`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `str`, `s1`, `s2`, `source`, `len`, `ptr`, `chr`, `i1` | DOM-строки и диапазоны сравнения/копирования. Операции utf8 и substring используют единицы, заданные конкретным строковым методом; ascii_only ограничивает преобразование регистра ASCII. |
| `list`, `col`, `index`, `name`, `length` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L50332)
- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L50333)
- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L50334)
- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L50335)
- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L50336)
- [`document\dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L50880)
- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L50881)
- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L50882)
- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L50883)
- [`document\dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L50884)
- [`document\dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L50885)
- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L50886)
- [`document\dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L50887) — Получить исходные символьные данные `dom_string`.
- [`document\dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L50888)
- [`document\dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L50889)
- [`document\dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L50890)
- [`document\dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L50891)
- [`document\dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L50892)
- [`document\dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L50893)
- [`document\dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L50894)
- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L50895)
- [`document\dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L50896)
- [`document\dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L50897)
- [`document\dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L50898)
- [`document\dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L50899)
- [`document\dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L50900)
- [`document\dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L50901)
- [`document\dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L50902)
- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L50907)
- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L50908)
- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L50909)
- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L50910)
- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L50911)
- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L50912)
- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L50913)
- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L50914)
- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L50915)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Пример: `document\dom\dom_string_byte_length`

Строка DOM с ASCII-текстом LMX имеет длину 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\dom\libdom\prepared\dom_string_byte_length(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | Живой `dom_string`, успешно созданный из трёх байтов `L,M,X` с явной длиной 3. |

Условия примера:

- Ссылка на строку должна жить до завершения вызова; затем освободите её через `dom_string_unref`. Число байтов отличается от числа символов.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L62)

<a id="purpose-events"></a>
## События

Listener хранит обработчик события. Его регистрируют на target с типом события, затем могут удалить; отправка события запускает обработку по правилам DOM.

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | Event target, listener и тип события. Capture выбирает фазу; handler получает событие и pw, success принимает результат dispatch. |

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L50220)
- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L50221)
- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L50222)
- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L50223)
- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L50224)
- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L50225)
- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L50226)
- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L50227)
- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L50647)
- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L50656)

[Все группы операторов](../operators.ru.md)
