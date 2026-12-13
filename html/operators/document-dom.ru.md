# Дерево документа DOM

Дерево документа DOM — библиотека LibDOM.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26587) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34531)

  Создайте instance parser Hubbub для фрагмента документа.

  **Результат:** error code

  **Форма вызова [`dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34531):**

  ```lm2
  document\dom\libdom\dom_hubbub_fragment_parser_create(input_params input_document input_parser input_fragment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте instance parser Hubbub

  </details>

  **Реализация C:** [parser.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-877)

  Источник: [parser.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-868) · [parser.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34518)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c8fe2ca89d9eb33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36841)

  Сообщите parser, что поток данных пуст.

  **Результат:** DOM_HUBBUB_OK в случае успеха, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on сбой базового parser DOMHUBBUB_UNKNOWN | <lwc_error>        on сбой libwapcaplet

  **Форма вызова [`dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36841):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_completed(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Уведомить parser о завершении синтаксического анализа

  </details>

  **Реализация C:** [parser.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1039)

  Источник: [parser.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1031) · [parser.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:36833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36833)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ab9d6a0f807683ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34547)

  Создайте instance parser Hubbub

  **Результат:** error code

  **Форма вызова [`dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34547):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_create(input_params input_parser input_document)
  ```

  **Реализация C:** [parser.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-750)

  Источник: [parser.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-741) · [parser.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:34536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34536)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_22dd82d4acca2ccb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36850)

  Уничтожить instance parser Hubbub

  **Форма вызова [`dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36850):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_destroy(input_parser)
  ```

  **Реализация C:** [parser.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-997)

  Источник: [parser.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-992) · [parser.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:36845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36845)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0df3eae5fc69d9d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34561)

  Получить кодировку документа

  **Результат:** имя кодировки

  **Форма вызова [`dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34561):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_get_encoding(input_parser input_source)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить кодировку

  </details>

  **Реализация C:** [parser.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1062)

  Источник: [parser.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1055) · [parser.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34552)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf9fbe7b242b8392).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34499)

  вставить данные в stream анализа, но не анализировать его

  **Форма вызова [`dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34499):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_insert_chunk(input_parser input_data input_length)
  ```

  **Реализация C:** [parser.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-982)

  Источник: [parser.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:34489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34489) · [parser.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:34489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34489)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c371a6fadd00e001).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34485)

  Разобрать фрагмент данных

  **Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

  **Форма вызова [`dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34485):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ данных с помощью parser Hubbub

  </details>

  **Реализация C:** [parser.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1019)

  Источник: [parser.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1010) · [parser.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:34474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34474)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b50c667beada9fea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34513)

  Установите состояние паузы анализа.

  **Результат:** DOM_HUBBUB_OK при успехе, DOM_HUBBUB_HUBBUB_ERR | <hubbub_error>  при сбое

  **Форма вызова [`dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34513):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_pause(input_parser input_pause)
  ```

  **Реализация C:** [parser.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=ru#line-1079)

  Источник: [parser.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:34504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34504) · [parser.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:34504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34504)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_20f78fe091e31cbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36938)

  Сообщите parser, что поток данных пуст.

  **Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

  Это заставит все оставшиеся данные пройти через parser.

  **Форма вызова [`dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36938):**

  ```lm2
  document\dom\libdom\dom_xml_parser_completed(input_parser)
  ```

  <a id="worked-capi_76fc9df448c63c6b"></a>
  **Пример на LMX · `dom_xml_parser_completed`**

  Соберём входные данные для `dom_xml_parser_completed` в одном описании метода.

  ```lm2
  ReadDomXmlParserCompleted:
      @document\dom\libdom\dom_xml_parser: parser
      return: document\dom\libdom\dom_xml_error
      run:
          return: document\dom\libdom\dom_xml_parser_completed(parser)
  ```

  При вызове `run` получим значение типа `dom_xml_error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [expat_xmlparser.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-607)

  Источник: [expat_xmlparser.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-598) · [xmlparser.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:36930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36930)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_76fc9df448c63c6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27486)

  Создайте instance parser XML.

  **Результат:** pointer на instance или NULL при исчерпании memory.

  int_enc игнорируется, поскольку он сделан из пчел.

  **Форма вызова [`dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27486):**

  ```lm2
  document\dom\libdom\dom_xml_parser_create(input_enc input_int_enc input_msg input_mctx input_document)
  ```

  **Реализация C:** [expat_xmlparser.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-479)

  Источник: [expat_xmlparser.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-466) · [xmlparser.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:27471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27471)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0540ac296697a9b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36947)

  Уничтожить instance parser XML.

  **Форма вызова [`dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36947):**

  ```lm2
  document\dom\libdom\dom_xml_parser_destroy(input_parser)
  ```

  **Реализация C:** [expat_xmlparser.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-566)

  Источник: [expat_xmlparser.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-560) · [xmlparser.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:36942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36942)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b769c88be061e49).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34738)

  Разобрать фрагмент данных

  **Результат:** DOM_XML_OK об успехе, DOM_XML_EXTERNAL_ERR | ошибка экспата при сбое

  **Форма вызова [`dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34738):**

  ```lm2
  document\dom\libdom\dom_xml_parser_parse_chunk(input_parser input_data input_len)
  ```

  **Реализация C:** [expat_xmlparser.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-584)

  Источник: [expat_xmlparser.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=ru#line-575) · [xmlparser.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:34727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34727)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_44c49a2d77b62056).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

<a id="purpose-attributes"></a>
## Атрибуты и пространства имён

Атрибут имеет имя, значение и связь с элементом. Запросы пространства имён и типа относятся к атрибуту; списки токенов представляют значения вроде набора классов.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27662)

  Получите значение bool этого атрибута.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool.

  **Форма вызова [`dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27662):**

  ```lm2
  document\dom\libdom\dom_attr_get_bool(input_a input_value)
  ```

  **Реализация C:** [attr.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-341)

  Источник: [attr.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-332) · [attr.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:27653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27653)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_26eda91c0dfe246a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27676)

  Получить integer значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом.

  **Форма вызова [`dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27676):**

  ```lm2
  document\dom\libdom\dom_attr_get_integer(input_a input_value)
  ```

  **Реализация C:** [attr.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-207)

  Источник: [attr.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-198) · [attr.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d8a68f74dfa1983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34784)

  **Форма вызова [`dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34784):**

  ```lm2
  document\dom\libdom\dom_attr_get_name(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:34776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34776)

  Источник: [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:34776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34776)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e566f430eee3ffd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34818)

  **Форма вызова [`dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34818):**

  ```lm2
  document\dom\libdom\dom_attr_get_schema_type_info(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:34810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34810)

  Источник: [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:34810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34810)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95c13a912ab02a0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27690)

  Получить короткое значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом.

  **Форма вызова [`dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27690):**

  ```lm2
  document\dom\libdom\dom_attr_get_short(input_a input_value)
  ```

  **Реализация C:** [attr.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-274)

  Источник: [attr.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-265) · [attr.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:27681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27681)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c5182171d499ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34764)

  **Форма вызова [`dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34764):**

  ```lm2
  document\dom\libdom\dom_attr_get_specified(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34756)

  Источник: [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34756)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6862d2f09e1f662a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36633)

  Ниже приведены API-интерфейсы нашей реализации.

  **Результат:** type

  **Форма вызова [`dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36633):**

  ```lm2
  document\dom\libdom\dom_attr_get_type(input_a)
  ```

  <a id="worked-capi_122ba09db486eb7e"></a>
  **Пример на LMX · `dom_attr_get_type`**

  Соберём входные данные для `dom_attr_get_type` в одном описании метода.

  ```lm2
  ReadDomAttrGetType:
      @document\dom\libdom\dom_attr: a
      return: document\dom\libdom\dom_attr_type
      run:
          return: document\dom\libdom\dom_attr_get_type(a)
  ```

  При вызове `run` получим значение типа `dom_attr_type`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти API определены для того, чтобы в HTML и других модулях DOM были некоторые атрибуты, type которых не DOMString, а uint32_t или boolean. Для этих type атрибутов клиенты должны вызвать один из следующих API, чтобы установить его.

  При создании узла Attr его type не задан, и его можно преобразовать в любой из четырех type. Как только type будет зафиксирован вызовом любого из четырех
  API:
  dom_attr_set_value
  dom_attr_set_integer
  dom_attr_set_short
  dom_attr_set_bool
  it нельзя изменить в будущем.

  Для атрибутов целого/короткого type/bool мы не предоставляем их строковое представление, поэтому при вызове dom_attr_get_value для этих трех type узлов атрибутов вы всегда будете получать пустой dom_string.
  Если вы хотите что-то сделать с узлом Attr, вы должны сначала узнать его type, вызвав dom_attr_get_type, прежде чем вы решите вызывать другие function dom_attr_get_*.

  Получить type узла Attr

  </details>

  **Реализация C:** [attr.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-193)

  Источник: [attr.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-187) · [attr.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:36626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36626)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_122ba09db486eb7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34791)

  **Форма вызова [`dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34791):**

  ```lm2
  document\dom\libdom\dom_attr_get_value(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:34776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34776)

  Источник: [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:34776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34776)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db536aeacf2af203).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34771)

  **Форма вызова [`dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34771):**

  ```lm2
  document\dom\libdom\dom_attr_is_id(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34756)

  Источник: [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34756)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_091c9d78e3d5f3a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36642)

  Сделать узел атрибута доступным только для чтения

  **Форма вызова [`dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36642):**

  ```lm2
  document\dom\libdom\dom_attr_mark_readonly(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите узел как атрибут только для чтения.

  </details>

  **Реализация C:** [attr.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-404)

  Источник: [attr.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-399) · [attr.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:36637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36637)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1845c03f8e4e9029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27648)

  Установите значение bool этого атрибута.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является атрибутом bool, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27648):**

  ```lm2
  document\dom\libdom\dom_attr_set_bool(input_a input_value)
  ```

  **Реализация C:** [attr.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-361)

  Источник: [attr.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-351) · [attr.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27638)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9769bedb3c881030).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27705)

  Установите integer значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является integer атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27705):**

  ```lm2
  document\dom\libdom\dom_attr_set_integer(input_a input_value)
  ```

  **Реализация C:** [attr.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-227)

  Источник: [attr.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-217) · [attr.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:27695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27695)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_492120e30e7467f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27720)

  Установите короткое значение этого атрибута

  **Результат:** DOM_NO_ERR в случае успеха, DOM_ATTR_WRONG_TYPE_ERR, если узел атрибута не является коротким атрибутом, DOM_NO_MODIFICATION_ALLOWED_ERR, если ::a доступен только для чтения.

  **Форма вызова [`dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27720):**

  ```lm2
  document\dom\libdom\dom_attr_set_short(input_a input_value)
  ```

  **Реализация C:** [attr.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-294)

  Источник: [attr.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=ru#line-284) · [attr.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27710)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_06a654ef9aee50c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34751)

  **Форма вызова [`dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34751):**

  ```lm2
  document\dom\libdom\dom_attr_set_value(input_attr input_value)
  ```

  **Реализация в заголовке:** [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:34743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34743)

  Источник: [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:34743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34743)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c632eba367b2900d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36578)

  Дополнительная function очистки namespace, вызываемая клиентом

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36578):**

  ```lm2
  document\dom\libdom\dom_namespace_finalise()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершение компонента namespace

  </details>

  **Реализация C:** [namespace.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=ru#line-85)

  Источник: [namespace.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=ru#line-80) · [dom.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fdom.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:36571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36571)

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

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L29068)

  Получите длину этого dom_html_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L29068):**

  ```lm2
  document\dom\libdom\dom_html_collection_get_length(input_col input_len)
  ```

  **Реализация C:** [html_collection.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-116)

  Источник: [html_collection.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-109) · [html_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29059)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e5ac8d8709e7ed8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L29084)

  Получить узел с определенным index

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L29084):**

  ```lm2
  document\dom\libdom\dom_html_collection_item(input_col input_index input_node)
  ```

  **Реализация C:** [html_collection.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-160)

  Источник: [html_collection.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-152) · [html_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29073)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b80a3f693bf0f14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L29054)

  Получить узел в коллекции по имени

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L29054):**

  ```lm2
  document\dom\libdom\dom_html_collection_named_item(input_col input_name input_node)
  ```

  **Реализация C:** [html_collection.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-212)

  Источник: [html_collection.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-204) · [html_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:29043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29043)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5771697c4bcef093).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36687)

  Запросить ссылку на эту коллекцию

  **Форма вызова [`dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36687):**

  ```lm2
  document\dom\libdom\dom_html_collection_ref(input_col)
  ```

  **Реализация C:** [html_collection.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-292)

  Источник: [html_collection.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-287) · [html_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:36682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36682)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7deca7081003c9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36693)

  Выпустите ссылку на эту коллекцию

  **Форма вызова [`dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36693):**

  ```lm2
  document\dom\libdom\dom_html_collection_unref(input_col)
  ```

  **Реализация C:** [html_collection.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-305)

  Источник: [html_collection.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=ru#line-300) · [html_collection.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:36682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36682)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be6f5ab1bcc698e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34703)

  Получите символ UCS-4  по index позиции, index должен быть в [0, длина), а длину можно получить, вызвав dom_string_length.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34703):**

  ```lm2
  document\dom\libdom\dom_string_at(input_str input_index input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите символ UCS4 по index позиции.

  </details>

  **Реализация C:** [string.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-493)

  Источник: [string.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-486) · [string.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:34691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34691)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1441c5225c1e03f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36621)

  Получите длину этого dom_string в byte.

  **Форма вызова [`dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36621):**

  ```lm2
  document\dom\libdom\dom_string_byte_length(input_str)
  ```

  **Реализация C:** [string.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-910)

  Источник: [string.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-906) · [string.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:36615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36615)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faf6f2a2f9a6c60e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36592)

  Без учета регистра сравнить две string DOM

  **Результат:** true, если string совпадают, в противном случае — false

  **Форма вызова [`dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36592):**

  ```lm2
  document\dom\libdom\dom_string_caseless_isequal(input_s1 input_s2)
  ```

  **Реализация C:** [string.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-254)

  Источник: [string.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-247) · [string.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:36583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36583)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f84968ec22e590a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27596)

  Сравнение string DOM и lwc_string без учета регистра

  **Результат:** true, если string совпадают, в противном случае — false

  Возвращает false, если любой из них равен NULL.

  **Форма вызова [`dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27596):**

  ```lm2
  document\dom\libdom\dom_string_caseless_lwc_isequal(input_s1 input_s2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Без учета регистра сравнить string DOM с lwc_string

  </details>

  **Реализация C:** [string.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-344)

  Источник: [string.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-335) · [string.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:27587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27587)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6c081f872517652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34609)

  Объединить две string dom

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращенную string будет сделана ссылка. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34609):**

  ```lm2
  document\dom\libdom\dom_string_concat(input_s1 input_s2 input_result)
  ```

  **Реализация C:** [string.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-544)

  Источник: [string.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-533) · [string.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:34597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34597)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_af30744b5e0f119f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

  <a id="scenario-more_data_dom_unicode_string"></a>
  **Соединить строки DOM с Unicode**

  Создадим строки α и beta, затем соединим их в одну строку DOM. Эти строки владеют своей копией данных и считают символы отдельно от байтов UTF-8.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libdom.lm2"

  DomUnicodeString:
      return: int
      run:
          @document\dom\libdom\dom_string: first
          @document\dom\libdom\dom_string: second
          @document\dom\libdom\dom_string: joined
          Standard\assert(document\dom\dom_string_create((cast: (const: @uint8_t) "α"), 2, @first) = DomNative\DOM_NO_ERR())
          Standard\assert(document\dom\dom_string_create((cast: (const: @uint8_t) "beta"), 4, @second) = DomNative\DOM_NO_ERR())
          Standard\assert(document\dom\dom_string_concat(first, second, @joined) = DomNative\DOM_NO_ERR())
          Standard\assert(document\dom\dom_string_length(joined) = 5 && document\dom\dom_string_byte_length(joined) = 6)
          Standard\assert(Standard\memcmp(document\dom\dom_string_data(joined), "αbeta", 6) = 0)
          document\dom\dom_string_unref(joined)
          document\dom\dom_string_unref(second)
          document\dom\dom_string_unref(first)
          Standard\puts("DOM string: 5 characters, 6 UTF-8 bytes")
          return: 0
  ```

  Результат αbeta содержит пять символов и шесть байтов. Проверим содержимое по длине, не предполагая завершающего нуля, затем освободим все три ссылки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dom_unicode_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dom_unicode_string.lm3&lang=ru&ref=main#line-1)

- [`document\dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27537)

  Создайте string DOM из string символов.

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

  Переданная string символов будет скопирована для использования возвращенной string DOM.

  **Форма вызова [`dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27537):**

  ```lm2
  document\dom\libdom\dom_string_create(input_ptr input_len input_str)
  ```

  **Реализация C:** [string.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-89)

  Источник: [string.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-75) · [string.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:27524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cc2e0c17fd035f7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27548)

  Создайте внутреннюю string DOM из string символов.

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  На возвращаемую string уже будет ссылка, поэтому нет необходимости явно ссылаться на нее.

  Переданная string символов будет скопирована для использования возвращенной string DOM.

  **Форма вызова [`dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27548):**

  ```lm2
  document\dom\libdom\dom_string_create_interned(input_ptr input_len input_str)
  ```

  **Реализация C:** [string.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-137)

  Источник: [string.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-123) · [string.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:27524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cdab38d0e4071443).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36611)

  Получите необработанные данные символов dom_string.

  **Результат:** pointer string C

  **Форма вызова [`dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36611):**

  ```lm2
  document\dom\libdom\dom_string_data(input_str)
  ```

  **Реализация C:** [string.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-896)

  Источник: [string.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-887) · [string.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:36604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36604)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e3d8eec69efbb889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36919)

  Уничтожить string DOM.

  **Форма вызова [`dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36919):**

  ```lm2
  document\dom\libdom\dom_string_destroy(input_str)
  ```

  **Реализация C:** [string.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-57)

  Источник: [string.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:36914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36914) · [string.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:36914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36914)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc4cc39fb54a9833).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36903)

  Вычислить хеш-значение из string dom

  **Результат:** Хэш-значение, связанное со string

  **Форма вызова [`dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36903):**

  ```lm2
  document\dom\libdom\dom_string_hash(input_str)
  ```

  **Реализация C:** [string.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-850)

  Источник: [string.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-844) · [string.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:36896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36896)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d7c906152f506317).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34678)

  Получить index первого вхождения символа в string dom

  **Результат:** index найденного символа или -1, если он не найден.

  **Форма вызова [`dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34678):**

  ```lm2
  document\dom\libdom\dom_string_index(input_str input_chr)
  ```

  **Реализация C:** [string.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-391)

  Источник: [string.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-384) · [string.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:34669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34669)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_07ca2307c14f2321).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34629)

  Вставьте данные в string dom в заданном месте.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory, DOM_INDEX_SIZE_ERR, если ::offset > len(::target).

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34629):**

  ```lm2
  document\dom\libdom\dom_string_insert(input_target input_source input_offset input_result)
  ```

  **Реализация C:** [string.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-661)

  Источник: [string.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-647) · [string.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:34614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34614)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_113604229fad01e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34664)

  Получить внутреннее представление string dom

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34664):**

  ```lm2
  document\dom\libdom\dom_string_intern(input_str input_lwcstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сделать dom_string интернированным

  </details>

  **Реализация C:** [string.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-173)

  Источник: [string.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-166) · [string.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:34655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34655)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95246c1e7b569256).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36600)

  Чувствительно к регистру сравнить две string DOM

  **Результат:** true, если string совпадают, в противном случае — false

  **Форма вызова [`dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36600):**

  ```lm2
  document\dom\libdom\dom_string_isequal(input_s1 input_s2)
  ```

  **Реализация C:** [string.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-207)

  Источник: [string.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-200) · [string.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:36583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36583)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_456e4765f59dd6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36910)

  Получить длину в символах string dom

  **Результат:** Длина string, в символах

  **Форма вызова [`dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36910):**

  ```lm2
  document\dom\libdom\dom_string_length(input_str)
  ```

  <a id="worked-capi_5d0f532024de640c"></a>
  **Пример на LMX · `dom_string_length`**

  Сравним результат `dom_string_length` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := document\dom\libdom\dom_string_length(str)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [string.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-469)

  Источник: [string.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-463) · [string.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:36896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36896)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d0f532024de640c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27604)

  Чувствительно к регистру сравнивайте string DOM и lwc_string.

  **Результат:** true, если string совпадают, в противном случае — false

  Возвращает false, если любой из них равен NULL.

  **Форма вызова [`dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27604):**

  ```lm2
  document\dom\libdom\dom_string_lwc_isequal(input_s1 input_s2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чувствительно к регистру сравнивайте string DOM со string lwc_string.

  </details>

  **Реализация C:** [string.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-309)

  Источник: [string.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-300) · [string.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:27587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27587)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f696c731d25c8f1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36892)

  Заявить ссылку на string DOM

  **Форма вызова [`dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36892):**

  ```lm2
  document\dom\libdom\dom_string_ref(input_str)
  ```

  **Реализация в заголовке:** [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:36886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36886)

  Источник: [string.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:36886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36886) · [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:36886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36886)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_00e39f5757f8ffa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34650)

  Заменить часть string dom

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34650):**

  ```lm2
  document\dom\libdom\dom_string_replace(input_target input_source input_i1 input_i2 input_result)
  ```

  **Реализация C:** [string.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-754)

  Источник: [string.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-741) · [string.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:34634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34634)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e879e4f0e423a822).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34686)

  Получить index последнего вхождения символа в string dom

  **Результат:** index найденного символа или -1, если он не найден.

  **Форма вызова [`dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34686):**

  ```lm2
  document\dom\libdom\dom_string_rindex(input_str input_chr)
  ```

  **Реализация C:** [string.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-428)

  Источник: [string.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-421) · [string.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:34669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34669)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2777e29a91c328b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34722)

  Извлечь подстроку из string dom

  **Результат:** DOM_NO_ERR при успехе, DOM_NO_MEM_ERR при нехватке memory.

  У возвращаемой string будет увеличено количество ссылок. Клиент должен разыменовать его, как только закончит с ним.

  **Форма вызова [`dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34722):**

  ```lm2
  document\dom\libdom\dom_string_substr(input_str input_i1 input_i2 input_result)
  ```

  **Реализация C:** [string.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-600)

  Источник: [string.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-588) · [string.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:34708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34708)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_02a86612b8add1fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34577)

  Создать строчную версию данной string

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34577):**

  ```lm2
  document\dom\libdom\dom_string_tolower(input_source input_ascii_only input_lower)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразовать данную string в нижний регистр

  примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

  </details>

  **Реализация C:** [string.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-977)

  Источник: [string.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-966) · [string.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:34566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34566)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f06760317d0337b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34592)

  Создать версию заданной string в верхнем регистре

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34592):**

  ```lm2
  document\dom\libdom\dom_string_toupper(input_source input_ascii_only input_upper)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразовать данную string в верхний регистр

  примечание: прямо сейчас вернет DOM_NOT_SUPPORTED_ERR, если ascii_only имеет значение false.

  </details>

  **Реализация C:** [string.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-931)

  Источник: [string.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-920) · [string.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:34581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34581)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_48bd23621b97dfda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36925)

  Освободите ссылку на string DOM.

  **Форма вызова [`dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36925):**

  ```lm2
  document\dom\libdom\dom_string_unref(input_str)
  ```

  **Реализация в заголовке:** [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:36914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36914)

  Источник: [string.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:36914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36914) · [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:36914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36914)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa4f38dd0dab1857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36495)

  **Форма вызова [`dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36495):**

  ```lm2
  document\dom\libdom\dom_tokenlist_add(input_list input_value)
  ```

  **Реализация C:** [tokenlist.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-490)

  Источник: [tokenlist.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36487) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f3345fb6d84dfe3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36523)

  **Форма вызова [`dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36523):**

  ```lm2
  document\dom\libdom\dom_tokenlist_contains(input_list input_value input_contains)
  ```

  **Реализация C:** [tokenlist.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-460)

  Источник: [tokenlist.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:36513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36513) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e428d7161f9f2d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35771)

  **Форма вызова [`dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35771):**

  ```lm2
  document\dom\libdom\dom_tokenlist_create(input_ele input_attr input_list)
  ```

  **Реализация C:** [tokenlist.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-284)

  Источник: [tokenlist.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:35760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35760) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9686a29f5088d874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36535)

  **Форма вызова [`dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36535):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_length(input_list input_length)
  ```

  **Реализация C:** [tokenlist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-381)

  Источник: [tokenlist.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:36528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36528)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83bfb8584b05765b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36482)

  **Форма вызова [`dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36482):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_value(input_list input_value)
  ```

  **Реализация C:** [tokenlist.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-429)

  Источник: [tokenlist.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:36475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36475)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b730f70316d7ff2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L37025)

  **Форма вызова [`dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L37025):**

  ```lm2
  document\dom\libdom\dom_tokenlist_ref(input_list)
  ```

  **Реализация C:** [tokenlist.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-331)

  Источник: [tokenlist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:37021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37021)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_530eef5206da1e52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36502)

  **Форма вызова [`dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36502):**

  ```lm2
  document\dom\libdom\dom_tokenlist_remove(input_list input_value)
  ```

  **Реализация C:** [tokenlist.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-522)

  Источник: [tokenlist.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36487) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ac9ab0a116bb9364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36508)

  **Форма вызова [`dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36508):**

  ```lm2
  document\dom\libdom\dom_tokenlist_set_value(input_list input_value)
  ```

  **Реализация C:** [tokenlist.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-444)

  Источник: [tokenlist.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36487)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d5388a42dd20bc23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L37030)

  **Форма вызова [`dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L37030):**

  ```lm2
  document\dom\libdom\dom_tokenlist_unref(input_list)
  ```

  **Реализация C:** [tokenlist.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=ru#line-344)

  Источник: [tokenlist.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:37021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37021)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_14d39661644dd59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Пример на LMX · `dom_string_byte_length`

Создадим строку DOM для текста `LMX` и узнаем объём текста в байтах перед копированием.

```lm2
DomTextBytes:
    const: @document\dom\libdom\dom_string: text
    return: size_t
    run:
        return: document\dom\libdom\dom_string_byte_length(text)
```

Получим 3 байта. Для других алфавитов число байтов может отличаться от числа букв. Освободите ссылку через `dom_string_unref`.

[`dom_string_byte_length`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faf6f2a2f9a6c60e) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L60)

**Практические примеры**

- [Соединить строки DOM с Unicode](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#scenario-more_data_dom_unicode_string)

<a id="purpose-events"></a>
## События

Listener хранит обработчик события. Его регистрируют на target с типом события, затем могут удалить; отправка события запускает обработку по правилам DOM.

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | Event target, listener и тип события. Capture выбирает фазу; handler получает событие и pw, success принимает результат dispatch. |

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27582)

  Создать EventListener.

  **Результат:** DOM_NO_ERR в случае успеха, DOM_NO_MEM_ERR в случае исчерпания memory.

  **Форма вызова [`dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27582):**

  ```lm2
  document\dom\libdom\dom_event_listener_create(input_handler input_pw input_listener)
  ```

  **Реализация C:** [event_listener.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-22)

  Источник: [event_listener.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-13) · [event_listener.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:27571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27571)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_536dc7fd13111ce2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36652)

  Заявить новую ссылку на object прослушивателя

  **Форма вызова [`dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36652):**

  ```lm2
  document\dom\libdom\dom_event_listener_ref(input_listener)
  ```

  <a id="worked-capi_c9fc7253b6267b89"></a>
  **Пример на LMX · `dom_event_listener_ref`**

  Посчитаем вызовы `dom_event_listener_ref` при обработке очередного элемента.

  ```lm2
  if: hasItem
      document\dom\libdom\dom_event_listener_ref(listener)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [event_listener.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-43)

  Источник: [event_listener.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-38) · [event_listener.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:36647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9fc7253b6267b89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36658)

  Освободите ссылку на object прослушивателя

  **Форма вызова [`dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36658):**

  ```lm2
  document\dom\libdom\dom_event_listener_unref(input_listener)
  ```

  **Реализация C:** [event_listener.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-53)

  Источник: [event_listener.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=ru#line-48) · [event_listener.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:36647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_37f3be83ffb6c985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27841)

  **Форма вызова [`dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27841):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener(input_et input_type input_listener input_capture)
  ```

  **Реализация в заголовке:** [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27829)

  Источник: [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27829) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd975816a48092a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27813)

  **Форма вызова [`dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27813):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  **Реализация в заголовке:** [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:27798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27798)

  Источник: [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:27798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27798) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e055b1cdb3d84e96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27864)

  **Форма вызова [`dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27864):**

  ```lm2
  document\dom\libdom\dom_event_target_dispatch_event(input_et input_evt input_success)
  ```

  **Реализация в заголовке:** [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:27855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27855)

  Источник: [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:27855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27855)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_96ff3a9d04ae7e04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27850)

  **Форма вызова [`dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27850):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener(input_et input_type input_listener input_capture)
  ```

  **Реализация в заголовке:** [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27829)

  Источник: [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27829) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_292c257040ea58cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27824)

  **Форма вызова [`dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27824):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  **Реализация в заголовке:** [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:27798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27798)

  Источник: [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:27798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27798) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34c6d13115e62a69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32579)

  **Форма вызова [`dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32579):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_event(input_element input_event)
  ```

  **Реализация через макрос:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-190) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:32572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32572)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50e8ebaebb4186e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32461)

  **Форма вызова [`dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32461):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_event(input_ele input_event)
  ```

  **Реализация через макрос:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-190) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:32454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32454)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_09a5bb87eae0c804).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DOM event (англ.)](https://en.wikipedia.org/wiki/DOM_event) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md)
