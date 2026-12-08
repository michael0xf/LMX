# Дерево документа DOM

Дерево документа DOM — библиотека LibDOM.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26473) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34430)

  Создайте instance parser Hubbub для фрагмента документа.

  **Результат:** error code

  **Форма вызова [`dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34430):**

  ```lm2
  document\dom\libdom\dom_hubbub_fragment_parser_create(input_params input_document input_parser input_fragment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-877)

  Источник: [parser.c:868](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L868) · [parser.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c8fe2ca89d9eb33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36654)

  Сообщите parser, что поток данных пуст.

  **Результат:** DOM_HUBBUB_OK в случае успеха, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on сбой базового parser DOMHUBBUB_UNKNOWN | <lwc_error>        on сбой libwapcaplet

  **Форма вызова [`dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36654):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_completed(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1039)

  Источник: [parser.c:1031](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1031) · [parser.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ab9d6a0f807683ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34446)

  Создайте instance parser Hubbub

  **Результат:** error code

  **Форма вызова [`dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34446):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_create(input_params input_parser input_document)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-750)

  Источник: [parser.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L741) · [parser.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_22dd82d4acca2ccb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36663)

  Уничтожить instance parser Hubbub

  **Форма вызова [`dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36663):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_destroy(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-997)

  Источник: [parser.c:992](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L992) · [parser.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0df3eae5fc69d9d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34460)

  Получить кодировку документа

  **Результат:** имя кодировки

  **Форма вызова [`dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34460):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_get_encoding(input_parser input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1062)

  Источник: [parser.c:1055](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1055) · [parser.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf9fbe7b242b8392).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34398)

  вставить данные в stream анализа, но не анализировать его

  **Форма вызова [`dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34398):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_insert_chunk(input_parser input_data input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-982)

  Источник: [parser.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L86) · [parser.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c371a6fadd00e001).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34384)

  Разобрать фрагмент данных

  **Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

  **Форма вызова [`dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34384):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1019)

  Источник: [parser.c:1010](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1010) · [parser.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b50c667beada9fea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34412)

  Установите состояние паузы анализа.

  **Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

  **Форма вызова [`dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34412):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_pause(input_parser input_pause)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1079)

  Источник: [parser.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L97) · [parser.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_20f78fe091e31cbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36751)

  Сообщите parser, что поток данных пуст.

  **Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

  Это заставит все оставшиеся данные пройти через parser.

  **Форма вызова [`dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36751):**

  ```lm2
  document\dom\libdom\dom_xml_parser_completed(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [expat_xmlparser.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-607)

  Источник: [expat_xmlparser.c:598](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L598) · [xmlparser.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_76fc9df448c63c6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27402)

  Создайте instance parser XML.

  **Результат:** pointer на instance или NULL при исчерпании memory.

  int_enc игнорируется, поскольку он сделан из пчел.

  **Форма вызова [`dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27402):**

  ```lm2
  document\dom\libdom\dom_xml_parser_create(input_enc input_int_enc input_msg input_mctx input_document)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [expat_xmlparser.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-479)

  Источник: [expat_xmlparser.c:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L466) · [xmlparser.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0540ac296697a9b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36760)

  Уничтожить instance parser XML.

  **Форма вызова [`dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36760):**

  ```lm2
  document\dom\libdom\dom_xml_parser_destroy(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [expat_xmlparser.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-566)

  Источник: [expat_xmlparser.c:560](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L560) · [xmlparser.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b769c88be061e49).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34637)

  Разобрать фрагмент данных

  **Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

  **Форма вызова [`dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34637):**

  ```lm2
  document\dom\libdom\dom_xml_parser_parse_chunk(input_parser input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [expat_xmlparser.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-584)

  Источник: [expat_xmlparser.c:575](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L575) · [xmlparser.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_44c49a2d77b62056).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

<a id="purpose-attributes"></a>
## Атрибуты и пространства имён

Атрибут имеет имя, значение и связь с элементом. Запросы пространства имён и типа относятся к атрибуту; списки токенов представляют значения вроде набора классов.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27576)

  Получите значение bool этого атрибута.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool.

  **Форма вызова [`dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27576):**

  ```lm2
  document\dom\libdom\dom_attr_get_bool(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-341)

  Источник: [attr.c:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L332) · [attr.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_26eda91c0dfe246a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27590)

  Получить integer значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом.

  **Форма вызова [`dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27590):**

  ```lm2
  document\dom\libdom\dom_attr_get_integer(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-207)

  Источник: [attr.c:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L198) · [attr.h:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d8a68f74dfa1983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34679)

  **Форма вызова [`dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34679):**

  ```lm2
  document\dom\libdom\dom_attr_get_name(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-53)

  Источник: [attr.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e566f430eee3ffd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34710)

  **Форма вызова [`dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34710):**

  ```lm2
  document\dom\libdom\dom_attr_get_schema_type_info(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-95)

  Источник: [attr.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95c13a912ab02a0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27604)

  Получить короткое значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом.

  **Форма вызова [`dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27604):**

  ```lm2
  document\dom\libdom\dom_attr_get_short(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-274)

  Источник: [attr.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L265) · [attr.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c5182171d499ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34661)

  **Форма вызова [`dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34661):**

  ```lm2
  document\dom\libdom\dom_attr_get_specified(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-61)

  Источник: [attr.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6862d2f09e1f662a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36446)

  Ниже приведены API-интерфейсы нашей реализации.

  **Результат:** type

  **Форма вызова [`dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36446):**

  ```lm2
  document\dom\libdom\dom_attr_get_type(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-193)

  Источник: [attr.c:187](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L187) · [attr.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_122ba09db486eb7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34685)

  **Форма вызова [`dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34685):**

  ```lm2
  document\dom\libdom\dom_attr_get_value(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-70)

  Источник: [attr.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db536aeacf2af203).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34667)

  **Форма вызова [`dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34667):**

  ```lm2
  document\dom\libdom\dom_attr_is_id(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-104)

  Источник: [attr.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_091c9d78e3d5f3a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36455)

  Сделать узел атрибута доступным только для чтения

  **Форма вызова [`dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36455):**

  ```lm2
  document\dom\libdom\dom_attr_mark_readonly(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-404)

  Источник: [attr.c:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L399) · [attr.h:144](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1845c03f8e4e9029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27562)

  Установите значение bool этого атрибута.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27562):**

  ```lm2
  document\dom\libdom\dom_attr_set_bool(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-361)

  Источник: [attr.c:351](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L351) · [attr.h:143](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9769bedb3c881030).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27619)

  Установите integer значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27619):**

  ```lm2
  document\dom\libdom\dom_attr_set_integer(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-227)

  Источник: [attr.c:217](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L217) · [attr.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_492120e30e7467f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27634)

  Установите короткое значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27634):**

  ```lm2
  document\dom\libdom\dom_attr_set_short(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attr.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-294)

  Источник: [attr.c:284](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L284) · [attr.h:141](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_06a654ef9aee50c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34649)

  **Форма вызова [`dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34649):**

  ```lm2
  document\dom\libdom\dom_attr_set_value(input_attr input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-78)

  Источник: [attr.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c632eba367b2900d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36391)

  Дополнительная function очистки namespace, вызываемая клиентом

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36391):**

  ```lm2
  document\dom\libdom\dom_namespace_finalise()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [namespace.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=ru#line-85)

  Источник: [namespace.c:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/namespace.c#L80) · [dom.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e1105d10562346f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

<a id="purpose-strings"></a>
## Строки и коллекции

Строка DOM хранит байты и использует счётчик ссылок. Коллекция предоставляет элементы по индексу или имени; длина строки и длина коллекции измеряют разные сущности.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `ele`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `result`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `str`, `s1`, `s2`, `source`, `len`, `ptr`, `chr`, `i1` | DOM-строки и диапазоны сравнения/копирования. Операции utf8 и substring используют единицы, заданные конкретным строковым методом; ascii_only ограничивает преобразование регистра ASCII. |
| `list`, `col`, `index`, `name`, `length` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28972)

  Получите длину этого dom_html_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28972):**

  ```lm2
  document\dom\libdom\dom_html_collection_get_length(input_col input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_collection.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-116)

  Источник: [html_collection.c:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L109) · [html_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e5ac8d8709e7ed8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28988)

  Получить узел с определенным index

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28988):**

  ```lm2
  document\dom\libdom\dom_html_collection_item(input_col input_index input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_collection.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-160)

  Источник: [html_collection.c:152](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L152) · [html_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b80a3f693bf0f14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28958)

  Получить узел в коллекции по имени

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28958):**

  ```lm2
  document\dom\libdom\dom_html_collection_named_item(input_col input_name input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_collection.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-212)

  Источник: [html_collection.c:204](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L204) · [html_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5771697c4bcef093).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36500)

  Запросить ссылку на эту коллекцию

  **Форма вызова [`dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36500):**

  ```lm2
  document\dom\libdom\dom_html_collection_ref(input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_collection.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-292)

  Источник: [html_collection.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L287) · [html_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7deca7081003c9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36506)

  Выпустите ссылку на эту коллекцию

  **Форма вызова [`dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36506):**

  ```lm2
  document\dom\libdom\dom_html_collection_unref(input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_collection.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-305)

  Источник: [html_collection.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L300) · [html_collection.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be6f5ab1bcc698e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34602)

  Получите символ UCS-4  по index позиции, index должен быть в [0, длина), а длину можно получить, вызвав dom_string_length.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34602):**

  ```lm2
  document\dom\libdom\dom_string_at(input_str input_index input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-493)

  Источник: [string.c:486](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L486) · [string.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1441c5225c1e03f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36434)

  Получите длину этого dom_string в byte.

  **Форма вызова [`dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36434):**

  ```lm2
  document\dom\libdom\dom_string_byte_length(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-910)

  Источник: [string.c:906](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L906) · [string.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faf6f2a2f9a6c60e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36405)

  Без учета регистра сравнить две string DOM

  **Результат:** true, если string совпадают, в противном случае — false

  **Форма вызова [`dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36405):**

  ```lm2
  document\dom\libdom\dom_string_caseless_isequal(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-254)

  Источник: [string.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L247) · [string.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f84968ec22e590a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27512)

  Сравнение string DOM и lwc_string без учета регистра

  **Результат:** true, если string совпадают, в противном случае — false

  Возвращает false, если любой из них равен NULL.

  **Форма вызова [`dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27512):**

  ```lm2
  document\dom\libdom\dom_string_caseless_lwc_isequal(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-344)

  Источник: [string.c:335](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L335) · [string.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6c081f872517652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34508)

  Объединить две string dom

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращенную string будет сделана ссылка. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34508):**

  ```lm2
  document\dom\libdom\dom_string_concat(input_s1 input_s2 input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-544)

  Источник: [string.c:533](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L533) · [string.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_af30744b5e0f119f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27453)

  Создайте string DOM из string символов.

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

  Переданная string символов будет скопирована для использования возвращенной string DOM.

  **Форма вызова [`dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27453):**

  ```lm2
  document\dom\libdom\dom_string_create(input_ptr input_len input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-89)

  Источник: [string.c:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L75) · [string.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cc2e0c17fd035f7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27464)

  Создайте внутреннюю string DOM из string символов.

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

  Переданная string символов будет скопирована для использования возвращенной string DOM.

  **Форма вызова [`dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27464):**

  ```lm2
  document\dom\libdom\dom_string_create_interned(input_ptr input_len input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-137)

  Источник: [string.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L123) · [string.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cdab38d0e4071443).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36424)

  Получите необработанные данные символов dom_string.

  **Результат:** pointer string C

  **Форма вызова [`dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36424):**

  ```lm2
  document\dom\libdom\dom_string_data(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-896)

  Источник: [string.c:887](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L887) · [string.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e3d8eec69efbb889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36732)

  Уничтожить string DOM.

  **Форма вызова [`dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36732):**

  ```lm2
  document\dom\libdom\dom_string_destroy(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-57)

  Источник: [string.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L32) · [string.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc4cc39fb54a9833).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36716)

  Вычислить хеш-значение из string dom

  **Результат:** Хэш-значение, связанное со string

  **Форма вызова [`dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36716):**

  ```lm2
  document\dom\libdom\dom_string_hash(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-850)

  Источник: [string.c:844](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L844) · [string.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d7c906152f506317).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34577)

  Получить index первого вхождения символа в string dom

  **Результат:** index найденного символа или -1, если он не найден.

  **Форма вызова [`dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34577):**

  ```lm2
  document\dom\libdom\dom_string_index(input_str input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-391)

  Источник: [string.c:384](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L384) · [string.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_07ca2307c14f2321).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34528)

  Вставьте данные в string dom в заданном месте.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory, DOM_INDEX_SIZE_ERR, если ::offset > len(::target).

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34528):**

  ```lm2
  document\dom\libdom\dom_string_insert(input_target input_source input_offset input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-661)

  Источник: [string.c:647](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L647) · [string.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_113604229fad01e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34563)

  Получить внутреннее представление string dom

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34563):**

  ```lm2
  document\dom\libdom\dom_string_intern(input_str input_lwcstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-173)

  Источник: [string.c:166](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L166) · [string.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95246c1e7b569256).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36413)

  Чувствительно к регистру сравнить две string DOM

  **Результат:** true, если string совпадают, в противном случае — false

  **Форма вызова [`dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36413):**

  ```lm2
  document\dom\libdom\dom_string_isequal(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-207)

  Источник: [string.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L200) · [string.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_456e4765f59dd6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36723)

  Получить длину в символах string dom

  **Результат:** Длина string, в символах

  **Форма вызова [`dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36723):**

  ```lm2
  document\dom\libdom\dom_string_length(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-469)

  Источник: [string.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L463) · [string.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d0f532024de640c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27520)

  Чувствительно к регистру сравнивайте string DOM и lwc_string.

  **Результат:** true, если string совпадают, в противном случае — false

  Возвращает false, если любой из них равен NULL.

  **Форма вызова [`dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27520):**

  ```lm2
  document\dom\libdom\dom_string_lwc_isequal(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-309)

  Источник: [string.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L300) · [string.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f696c731d25c8f1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36705)

  Заявить ссылку на string DOM

  **Форма вызова [`dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36705):**

  ```lm2
  document\dom\libdom\dom_string_ref(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-25)

  Источник: [string.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L24) · [string.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_00e39f5757f8ffa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34549)

  Заменить часть string dom

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34549):**

  ```lm2
  document\dom\libdom\dom_string_replace(input_target input_source input_i1 input_i2 input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-754)

  Источник: [string.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L741) · [string.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e879e4f0e423a822).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34585)

  Получить index последнего вхождения символа в string dom

  **Результат:** index найденного символа или -1, если он не найден.

  **Форма вызова [`dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34585):**

  ```lm2
  document\dom\libdom\dom_string_rindex(input_str input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-428)

  Источник: [string.c:421](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L421) · [string.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2777e29a91c328b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34621)

  Извлечь подстроку из string dom

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34621):**

  ```lm2
  document\dom\libdom\dom_string_substr(input_str input_i1 input_i2 input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-600)

  Источник: [string.c:588](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L588) · [string.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_02a86612b8add1fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34476)

  Создать строчную версию данной string

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34476):**

  ```lm2
  document\dom\libdom\dom_string_tolower(input_source input_ascii_only input_lower)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-977)

  Источник: [string.c:966](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L966) · [string.h:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f06760317d0337b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34491)

  Создать версию заданной string в верхнем регистре

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34491):**

  ```lm2
  document\dom\libdom\dom_string_toupper(input_source input_ascii_only input_upper)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-931)

  Источник: [string.c:920](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L920) · [string.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_48bd23621b97dfda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36738)

  Освободите ссылку на string DOM.

  **Форма вызова [`dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36738):**

  ```lm2
  document\dom\libdom\dom_string_unref(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-36)

  Источник: [string.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L35) · [string.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa4f38dd0dab1857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36311)

  **Форма вызова [`dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36311):**

  ```lm2
  document\dom\libdom\dom_tokenlist_add(input_list input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-490)

  Источник: [tokenlist.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L39) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f3345fb6d84dfe3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36337)

  **Форма вызова [`dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36337):**

  ```lm2
  document\dom\libdom\dom_tokenlist_contains(input_list input_value input_contains)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-460)

  Источник: [tokenlist.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L37) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e428d7161f9f2d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35613)

  **Форма вызова [`dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35613):**

  ```lm2
  document\dom\libdom\dom_tokenlist_create(input_ele input_attr input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-284)

  Источник: [tokenlist.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L21) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9686a29f5088d874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36349)

  **Форма вызова [`dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36349):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_length(input_list input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-381)

  Источник: [tokenlist.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83bfb8584b05765b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36299)

  **Форма вызова [`dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36299):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_value(input_list input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-429)

  Источник: [tokenlist.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b730f70316d7ff2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36838)

  **Форма вызова [`dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36838):**

  ```lm2
  document\dom\libdom\dom_tokenlist_ref(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-331)

  Источник: [tokenlist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_530eef5206da1e52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36317)

  **Форма вызова [`dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36317):**

  ```lm2
  document\dom\libdom\dom_tokenlist_remove(input_list input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-522)

  Источник: [tokenlist.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L41) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ac9ab0a116bb9364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36323)

  **Форма вызова [`dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36323):**

  ```lm2
  document\dom\libdom\dom_tokenlist_set_value(input_list input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-444)

  Источник: [tokenlist.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d5388a42dd20bc23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36843)

  **Форма вызова [`dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36843):**

  ```lm2
  document\dom\libdom\dom_tokenlist_unref(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tokenlist.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-344)

  Источник: [tokenlist.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_14d39661644dd59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Шаблон вызова: `document\dom\dom_string_byte_length`

Строка DOM с ASCII-текстом LMX имеет длину 3 байта.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\dom\libdom\const_dom_string: str
        return: size_t
        run:
            return: document\dom\dom_string_byte_length(str)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | Live dom_string created successfully from the three bytes L,M,X with an explicit length of 3. |

Условия этого примера:

- Keep the string reference live and release it with dom_string_unref after the call; byte count is distinct from character count.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-events"></a>
## События

Listener хранит обработчик события. Его регистрируют на target с типом события, затем могут удалить; отправка события запускает обработку по правилам DOM.

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | Event target, listener и тип события. Capture выбирает фазу; handler получает событие и pw, success принимает результат dispatch. |

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27498)

  Создать EventListener.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

  **Форма вызова [`dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27498):**

  ```lm2
  document\dom\libdom\dom_event_listener_create(input_handler input_pw input_listener)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [event_listener.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-22)

  Источник: [event_listener.c:13](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L13) · [event_listener.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_536dc7fd13111ce2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36465)

  Заявить новую ссылку на object прослушивателя

  **Форма вызова [`dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36465):**

  ```lm2
  document\dom\libdom\dom_event_listener_ref(input_listener)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [event_listener.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-43)

  Источник: [event_listener.c:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L38) · [event_listener.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9fc7253b6267b89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36471)

  Освободите ссылку на object прослушивателя

  **Форма вызова [`dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36471):**

  ```lm2
  document\dom\libdom\dom_event_listener_unref(input_listener)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [event_listener.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-53)

  Источник: [event_listener.c:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L48) · [event_listener.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_37f3be83ffb6c985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27750)

  **Форма вызова [`dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27750):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener(input_et input_type input_listener input_capture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-48)

  Источник: [event_target.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L48) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd975816a48092a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27725)

  **Форма вызова [`dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27725):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-82)

  Источник: [event_target.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L82) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e055b1cdb3d84e96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27772)

  **Форма вызова [`dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27772):**

  ```lm2
  document\dom\libdom\dom_event_target_dispatch_event(input_et input_evt input_success)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-72)

  Источник: [event_target.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_96ff3a9d04ae7e04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27758)

  **Форма вызова [`dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27758):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener(input_et input_type input_listener input_capture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-60)

  Источник: [event_target.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L60) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_292c257040ea58cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27734)

  **Форма вызова [`dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27734):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-96)

  Источник: [event_target.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L96) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34c6d13115e62a69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32479)

  **Форма вызова [`dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32479):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_event(input_element input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-190) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50e8ebaebb4186e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32361)

  **Форма вызова [`dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32361):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_event(input_ele input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-190) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_09a5bb87eae0c804).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md)
