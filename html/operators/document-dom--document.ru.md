# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L27070) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L35706)

  **Форма вызова [`dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L35706):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
  ```

  **Реализация в заголовке:** [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:35696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35696)

  Источник: [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:35696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35696) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35696)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddc4f6b345b30f69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35655)

  **Форма вызова [`dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35655):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:35643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35643)

  Источник: [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:35643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35643) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35643)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2028d0e47ba53fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L35722)

  **Форма вызова [`dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L35722):**

  ```lm2
  document\dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:35711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35711)

  Источник: [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:35711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35711) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8bd5fdfe3b73597a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L35737)

  **Форма вызова [`dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L35737):**

  ```lm2
  document\dom\libdom\dom_document_create_comment(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:35727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35727)

  Источник: [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:35727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35727) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_98fc7a2ee51d86b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L35910)

  **Форма вызова [`dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L35910):**

  ```lm2
  document\dom\libdom\dom_document_create_document_fragment(input_doc input_result)
  ```

  <a id="worked-capi_9b60990a77d2353f"></a>
  **Пример на LMX · `dom_document_create_document_fragment`**

  Вызовем `dom_document_create_document_fragment` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_create_document_fragment(doc givenResult)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:35901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35901)

  Источник: [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:35901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35901) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35901)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b60990a77d2353f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L35769)

  **Форма вызова [`dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L35769):**

  ```lm2
  document\dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
  ```

  **Реализация в заголовке:** [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:35757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35757)

  Источник: [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:35757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35757) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35757)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1851bbb85c0840cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L35673)

  **Форма вызова [`dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L35673):**

  ```lm2
  document\dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:35660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35660)

  Источник: [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:35660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35660) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35660)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f247e4be0e7e1059).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L35785)

  **Форма вызова [`dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L35785):**

  ```lm2
  document\dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
  ```

  **Реализация в заголовке:** [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:35774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35774)

  Источник: [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:35774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35774) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35774)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4263f8b82ae56667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L35638)

  **Форма вызова [`dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L35638):**

  ```lm2
  document\dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:35626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35626)

  Источник: [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:35626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35626) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6e868d2ac76a12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L35816)

  **Форма вызова [`dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L35816):**

  ```lm2
  document\dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:35806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35806)

  Источник: [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:35806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35806) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_71d1970be4014ea5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L35994)

  **Форма вызова [`dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L35994):**

  ```lm2
  document\dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
  ```

  **Реализация в заголовке:** [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:35982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35982)

  Источник: [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:35982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35982) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35982)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f653a5e9efb81b41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L35753)

  **Форма вызова [`dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L35753):**

  ```lm2
  document\dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
  ```

  **Реализация в заголовке:** [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:35742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35742)

  Источник: [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:35742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35742) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35742)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c598ba829fec7a78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35801)

  **Форма вызова [`dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35801):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
  ```

  **Реализация в заголовке:** [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:35790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35790)

  Источник: [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:35790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35790) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35790)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3678ac13be0273d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35691)

  **Форма вызова [`dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35691):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:35678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35678)

  Источник: [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:35678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35678) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35678)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b33e7599c79e20e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L35956)

  **Форма вызова [`dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L35956):**

  ```lm2
  document\dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
  ```

  **Реализация в заголовке:** [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:35942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35942)

  Источник: [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:35942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35942) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35942)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7204e295937a1fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L37572)

  **Форма вызова [`dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L37572):**

  ```lm2
  document\dom\libdom\dom_document_normalize(input_doc)
  ```

  <a id="worked-capi_ebbf5e7047cfd6d0"></a>
  **Пример на LMX · `dom_document_normalize`**

  Вызовем `dom_document_normalize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_normalize(doc)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:37566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37566)

  Источник: [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:37566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37566) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:37566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37566)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebbf5e7047cfd6d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L35977)

  **Форма вызова [`dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L35977):**

  ```lm2
  document\dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:35961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35961)

  Источник: [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:35961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35961) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35961)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b157ca2889c79eee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L35923)

  **Форма вызова [`dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L35923):**

  ```lm2
  document\dom\libdom\dom_document_get_doctype(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:35915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35915)

  Источник: [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:35915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35915) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35915)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0fada98327dd9abe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L35937)

  **Форма вызова [`dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L35937):**

  ```lm2
  document\dom\libdom\dom_document_get_document_element(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:35928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35928)

  Источник: [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:35928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35928) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35928)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bf897f0e0832027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L35896)

  **Форма вызова [`dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L35896):**

  ```lm2
  document\dom\libdom\dom_document_get_dom_config(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:35888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35888)

  Источник: [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:35888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35888) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35888)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9ee7995830edae0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L35849)

  **Форма вызова [`dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L35849):**

  ```lm2
  document\dom\libdom\dom_document_get_implementation(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:35841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35841)

  Источник: [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:35841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35841) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35841)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cae7e7e37a15303e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L28396)

  **Форма вызова [`dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L28396):**

  ```lm2
  document\dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28388)

  Источник: [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28388) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28388)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1ebfcbe4a5ad8a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35829)

  **Форма вызова [`dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35829):**

  ```lm2
  document\dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821)

  Источник: [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6efa0295ddc79b0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L35869)

  **Форма вызова [`dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L35869):**

  ```lm2
  document\dom\libdom\dom_document_get_uri(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  Источник: [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_255d1a837001c499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L35876)

  **Форма вызова [`dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L35876):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  Источник: [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b67da83fdb406b51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35836)

  **Форма вызова [`dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35836):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821)

  Источник: [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35821)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8400e25db2c1d57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35883)

  **Форма вызова [`dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35883):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_version(input_doc input_result)
  ```

  <a id="worked-capi_67077679e279ca23"></a>
  **Пример на LMX · `dom_document_get_xml_version`**

  Вызовем `dom_document_get_xml_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_get_xml_version(doc givenResult)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  Источник: [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35854)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67077679e279ca23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L28383)

  **Форма вызова [`dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L28383):**

  ```lm2
  document\dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
  ```

  **Реализация в заголовке:** [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-462) · [Адаптер LMX: document.lm2:28375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28375)

  Источник: [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-462) · [Адаптер LMX: document.lm2:28375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28375) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:28375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28375)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d9925e1343040494).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35596)

  **Форма вызова [`dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35596):**

  ```lm2
  document\dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
  ```

  **Реализация в заголовке:** [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35588)

  Источник: [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35588) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35588)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e118e5a4d721a82e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L35609)

  **Форма вызова [`dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L35609):**

  ```lm2
  document\dom\libdom\dom_document_set_uri(input_doc input_uri)
  ```

  **Реализация в заголовке:** [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35601)

  Источник: [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35601) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35601)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d4ea939e7bf0e3f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35584)

  **Форма вызова [`dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35584):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
  ```

  **Реализация в заголовке:** [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:35576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35576)

  Источник: [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:35576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35576) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35576)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3d47652c366015f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35621)

  **Форма вызова [`dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35621):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_version(input_doc input_version)
  ```

  **Реализация в заголовке:** [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:35613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35613)

  Источник: [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:35613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35613) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35613)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a7ceae207b74be8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L36041)

  **Форма вызова [`dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L36041):**

  ```lm2
  document\dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:36033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36033)

  Источник: [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:36033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36033)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cc7b6e4246aa76e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L36007)

  **Форма вызова [`dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L36007):**

  ```lm2
  document\dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  Источник: [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed9678d10db7a547).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L36014)

  **Форма вызова [`dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L36014):**

  ```lm2
  document\dom\libdom\dom_document_type_get_name(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  Источник: [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e3dc42a6f6df72fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L36048)

  **Форма вызова [`dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L36048):**

  ```lm2
  document\dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:36033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36033)

  Источник: [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:36033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36033)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a73cc3ddfe24f92d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L36021)

  **Форма вызова [`dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L36021):**

  ```lm2
  document\dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  Источник: [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5833d6487a7f1125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L36028)

  **Форма вызова [`dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L36028):**

  ```lm2
  document\dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  Источник: [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee51f25d9647870c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L37317)

  **Форма вызова [`dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L37317):**

  ```lm2
  document\dom\libdom\dom_html_document_close(input_doc)
  ```

  **Реализация в заголовке:** [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:37312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37312)

  Источник: [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:37312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37312)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6042ca4a9a953a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L29971)

  **Форма вызова [`dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L29971):**

  ```lm2
  document\dom\libdom\dom_html_document_get_body(input_doc input_body)
  ```

  **Реализация в заголовке:** [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:29964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29964)

  Источник: [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:29964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29964)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d95ac8aa64b198).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L29879)

  **Форма вызова [`dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L29879):**

  ```lm2
  document\dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
  ```

  **Реализация в заголовке:** [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:29872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29872)

  Источник: [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:29872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29872)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b34e55e1ee395d36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L29890)

  **Форма вызова [`dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L29890):**

  ```lm2
  document\dom\libdom\dom_html_document_get_domain(input_doc input_domain)
  ```

  **Реализация в заголовке:** [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:29883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29883)

  Источник: [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:29883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29883)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a71fc049f61d4f06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L29867)

  **Форма вызова [`dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L29867):**

  ```lm2
  document\dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
  ```

  **Реализация в заголовке:** [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29858)

  Источник: [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29858) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1a0b65d6f670348a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L29959)

  **Форма вызова [`dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L29959):**

  ```lm2
  document\dom\libdom\dom_html_document_get_links(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29928)

  Источник: [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29928)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7f1e860cde6bd7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L29901)

  **Форма вызова [`dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L29901):**

  ```lm2
  document\dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
  ```

  **Реализация в заголовке:** [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29894)

  Источник: [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29894)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c31774732d48d57b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L29912)

  **Форма вызова [`dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L29912):**

  ```lm2
  document\dom\libdom\dom_html_document_get_title(input_doc input_title)
  ```

  **Реализация в заголовке:** [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:29905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29905)

  Источник: [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:29905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29905)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2266bd3d818feb4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L29923)

  **Форма вызова [`dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L29923):**

  ```lm2
  document\dom\libdom\dom_html_document_get_url(input_doc input_url)
  ```

  **Реализация в заголовке:** [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:29916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29916)

  Источник: [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:29916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29916)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_40974c8e2e7ba94e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L37322)

  **Форма вызова [`dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L37322):**

  ```lm2
  document\dom\libdom\dom_html_document_open(input_doc)
  ```

  **Реализация в заголовке:** [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:37312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37312)

  Источник: [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:37312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37312)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_79a280436ef449d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L29983)

  **Форма вызова [`dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L29983):**

  ```lm2
  document\dom\libdom\dom_html_document_set_body(input_doc input_body)
  ```

  **Реализация в заголовке:** [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29976)

  Источник: [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29976)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_745ecf98400d488e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L29825)

  **Форма вызова [`dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L29825):**

  ```lm2
  document\dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
  ```

  **Реализация в заголовке:** [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:29818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29818)

  Источник: [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:29818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29818)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd5438b90f324930).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L29853)

  **Форма вызова [`dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L29853):**

  ```lm2
  document\dom\libdom\dom_html_document_set_title(input_doc input_title)
  ```

  **Реализация в заголовке:** [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:29846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29846)

  Источник: [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:29846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29846)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d593904c4ce769ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L29836)

  **Форма вызова [`dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L29836):**

  ```lm2
  document\dom\libdom\dom_html_document_write(input_doc input_text)
  ```

  **Реализация в заголовке:** [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:29829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29829)

  Источник: [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:29829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29829) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83eaad055c43b203).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L29842)

  **Форма вызова [`dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L29842):**

  ```lm2
  document\dom\libdom\dom_html_document_writeln(input_doc input_text)
  ```

  **Реализация в заголовке:** [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:29829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29829)

  Источник: [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:29829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29829) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d22767131226816).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L29252)

  **Форма вызова [`dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L29252):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_href(input_element input_href)
  ```

  **Реализация через макрос:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-183) · [тело макроса: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-146)

  Источник: [html_base_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29245)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19dd6a0c35ae7ec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29263)

  **Форма вызова [`dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29263):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_target(input_element input_target)
  ```

  **Реализация через макрос:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-184) · [тело макроса: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-146)

  Источник: [html_base_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:29256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29256)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1408a9bad95dd18c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L29229)

  **Форма вызова [`dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L29229):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_href(input_element input_href)
  ```

  **Реализация через макрос:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-183) · [тело макроса: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-163)

  Источник: [html_base_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29222)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a409fd6f1294959).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29240)

  **Форма вызова [`dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29240):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_target(input_element input_target)
  ```

  **Реализация через макрос:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-184) · [тело макроса: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-163)

  Источник: [html_base_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:29233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29233)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_53d5854f8f5e6929).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L29418)

  **Форма вызова [`dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L29418):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
  ```

  **Реализация через макрос:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-185) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:29411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29411)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7e1039fad3743f41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L29429)

  **Форма вызова [`dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L29429):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_background(input_ele input_background)
  ```

  **Реализация через макрос:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-186) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:29422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bba7c04a10b3d898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L29440)

  **Форма вызова [`dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L29440):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
  ```

  **Реализация через макрос:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-187) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:29433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94aed3daebf1b13f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L29451)

  **Форма вызова [`dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L29451):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_link(input_ele input_link)
  ```

  **Реализация через макрос:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-188) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29444)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72fd89a7a796a468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L29462)

  **Форма вызова [`dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L29462):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_text(input_ele input_text)
  ```

  **Реализация через макрос:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-189) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:29455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29455)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b78e80036c8c3c9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L29473)

  **Форма вызова [`dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L29473):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
  ```

  **Реализация через макрос:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-190) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:29466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29466)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_457ba65d8a110718).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L29351)

  **Форма вызова [`dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L29351):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
  ```

  **Реализация через макрос:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-185) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:29344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29344)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e32b466b0a75950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L29362)

  **Форма вызова [`dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L29362):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_background(input_ele input_background)
  ```

  **Реализация через макрос:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-186) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:29355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29355)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f0ae64158fb7d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L29373)

  **Форма вызова [`dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L29373):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
  ```

  **Реализация через макрос:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-187) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:29366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29366)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46dffe23a80333bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L29384)

  **Форма вызова [`dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L29384):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_link(input_ele input_link)
  ```

  **Реализация через макрос:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-188) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:29377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29377)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2258a054e7af04dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L29395)

  **Форма вызова [`dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L29395):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_text(input_ele input_text)
  ```

  **Реализация через макрос:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-189) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:29388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29388)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_edf560074a2de5c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L29406)

  **Форма вызова [`dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L29406):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
  ```

  **Реализация через макрос:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-190) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:29399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29399)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7581ab1f1024b9db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L36471)

  **Форма вызова [`dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L36471):**

  ```lm2
  document\dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
  ```

  **Реализация в заголовке:** [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:36463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36463)

  Источник: [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:36463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36463)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d7b89e1938a1080).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L36483)

  **Форма вызова [`dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L36483):**

  ```lm2
  document\dom\libdom\dom_html_element_get_dir(input_element input_dir)
  ```

  **Реализация в заголовке:** [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:36475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36475)

  Источник: [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:36475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36475)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f8ab384c83a01a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L36495)

  **Форма вызова [`dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L36495):**

  ```lm2
  document\dom\libdom\dom_html_element_get_id(input_element input_id)
  ```

  **Реализация в заголовке:** [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36487)

  Источник: [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36487)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc529c4d165a2d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L36507)

  **Форма вызова [`dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L36507):**

  ```lm2
  document\dom\libdom\dom_html_element_get_lang(input_element input_lang)
  ```

  **Реализация в заголовке:** [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:36499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36499)

  Источник: [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:36499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36499)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cea6d9c57a485848).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L28267)

  **Форма вызова [`dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L28267):**

  ```lm2
  document\dom\libdom\dom_html_element_get_tag_type(input_element input_type)
  ```

  **Реализация в заголовке:** [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:28259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28259)

  Источник: [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:28259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28259)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_838ea88fa33e7c3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L36519)

  **Форма вызова [`dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L36519):**

  ```lm2
  document\dom\libdom\dom_html_element_get_title(input_element input_title)
  ```

  **Реализация в заголовке:** [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:36511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36511)

  Источник: [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:36511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36511)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0b3157715cea927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L36410)

  **Форма вызова [`dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L36410):**

  ```lm2
  document\dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
  ```

  **Реализация в заголовке:** [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:36402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36402)

  Источник: [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:36402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36402)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8c84e56bda071e8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L36422)

  **Форма вызова [`dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L36422):**

  ```lm2
  document\dom\libdom\dom_html_element_set_dir(input_element input_dir)
  ```

  **Реализация в заголовке:** [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:36414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36414)

  Источник: [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:36414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36414)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faa5bbbf4169e4b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L36434)

  **Форма вызова [`dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L36434):**

  ```lm2
  document\dom\libdom\dom_html_element_set_id(input_element input_id)
  ```

  **Реализация в заголовке:** [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:36426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36426)

  Источник: [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:36426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36426)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c511003290f86e7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L36446)

  **Форма вызова [`dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L36446):**

  ```lm2
  document\dom\libdom\dom_html_element_set_lang(input_element input_lang)
  ```

  **Реализация в заголовке:** [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:36438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36438)

  Источник: [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:36438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36438)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8988dd36e8f1fde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L36458)

  **Форма вызова [`dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L36458):**

  ```lm2
  document\dom\libdom\dom_html_element_set_title(input_element input_title)
  ```

  **Реализация в заголовке:** [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:36450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36450)

  Источник: [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:36450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36450)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a359cd288f3e06b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L36543)

  **Форма вызова [`dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L36543):**

  ```lm2
  document\dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
  ```

  **Реализация C:** [html_head_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=ru#line-146)

  Источник: [html_head_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=ru#line-15) · [Адаптер LMX: document.lm2:36536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36536)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c6774ccef3fffde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L36531)

  **Форма вызова [`dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L36531):**

  ```lm2
  document\dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
  ```

  **Реализация C:** [html_head_element.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=ru#line-161)

  Источник: [html_head_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:36524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85027bce02526144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L36567)

  **Форма вызова [`dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L36567):**

  ```lm2
  document\dom\libdom\dom_html_html_element_get_version(input_element input_version)
  ```

  <a id="worked-capi_7b6dee0ec45cb7dc"></a>
  **Пример на LMX · `dom_html_html_element_get_version`**

  Вызовем `dom_html_html_element_get_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_html_element_get_version(element version)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_html_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=ru#line-147)

  Источник: [html_html_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=ru#line-15) · [Адаптер LMX: document.lm2:36560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36560)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b6dee0ec45cb7dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L36555)

  **Форма вызова [`dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L36555):**

  ```lm2
  document\dom\libdom\dom_html_html_element_set_version(input_element input_version)
  ```

  **Реализация C:** [html_html_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=ru#line-162)

  Источник: [html_html_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:36548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36548)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e2c650457db8d7ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L32022)

  **Форма вызова [`dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L32022):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
  ```

  **Реализация через макрос:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-181) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-15) · [Адаптер LMX: document.lm2:32015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32015)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5af734f40497c23d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L32033)

  **Форма вызова [`dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L32033):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
  ```

  **Реализация через макрос:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-182) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:32026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32026)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_004bc4421db0f779).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32044)

  **Форма вызова [`dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32044):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-183) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:32037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32037)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdca6dab67646a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L32055)

  **Форма вызова [`dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L32055):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
  ```

  **Реализация через макрос:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-184) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:32048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32048)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_eb3171381a113d44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L31977)

  **Форма вызова [`dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L31977):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
  ```

  **Реализация через макрос:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-181) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:31970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31970)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c119d16d02f9cb56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31988)

  **Форма вызова [`dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31988):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
  ```

  **Реализация через макрос:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-182) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31981)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64cab9d07cabad98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31999)

  **Форма вызова [`dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31999):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-183) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:31992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31992)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_25f46a2611f526b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L32010)

  **Форма вызова [`dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L32010):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
  ```

  **Реализация через макрос:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-184) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:32003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f8d1c4c5877f752).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L33170)

  Получить асинхронное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L33170):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_async(input_ele input_async)
  ```

  **Реализация C:** [html_script_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-230)

  Источник: [html_script_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-223) · [html_script_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_14d70a3053cc4998).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L33195)

  **Форма вызова [`dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L33195):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-191) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:33188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33188)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_140eb60c24f406d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L33183)

  Получить свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L33183):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
  ```

  **Реализация C:** [html_script_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-202)

  Источник: [html_script_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-195) · [html_script_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:33174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33174)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d91acd652e37defc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L33087)

  Чтение flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L33087):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
  ```

  **Реализация C:** [html_script_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-286)

  Источник: [html_script_element.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-279) · [html_script_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:33078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33078)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bebd2df0553fb1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L33239)

  **Форма вызова [`dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L33239):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
  ```

  **Реализация через макрос:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-189) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:33232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33232)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2efbf7ca99e61e2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L33206)

  **Форма вызова [`dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L33206):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_src(input_ele input_src)
  ```

  **Реализация через макрос:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-192) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33199)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c1a785346584cae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33252)

  Получить свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33252):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_text(input_element input_text)
  ```

  **Реализация C:** [html_script_element.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-258)

  Источник: [html_script_element.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-251) · [html_script_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:33243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33243)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a18aef44e8a5188b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33217)

  **Форма вызова [`dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33217):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-193) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:33210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35b32f9fbc35b974).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L33060)

  Установите свойство async

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L33060):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_async(input_ele input_async)
  ```

  **Реализация C:** [html_script_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-244)

  Источник: [html_script_element.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-237) · [html_script_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:33051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33051)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d7db2515ec738fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L33099)

  **Форма вызова [`dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L33099):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-191) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:33092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33092)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31d803238e17a5d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L33073)

  Установите свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L33073):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
  ```

  **Реализация C:** [html_script_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-216)

  Источник: [html_script_element.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-209) · [html_script_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:33064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12478cd0f63b29a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L33046)

  Установите flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L33046):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
  ```

  **Реализация C:** [html_script_element.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-305)

  Источник: [html_script_element.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-298) · [html_script_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:33037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33037)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13bcd835af4136e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L33143)

  **Форма вызова [`dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L33143):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
  ```

  **Реализация через макрос:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-189) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:33136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33136)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d8ec4c56e86144ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L33121)

  **Форма вызова [`dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L33121):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_src(input_ele input_src)
  ```

  **Реализация через макрос:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-192) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:33114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33114)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d73bd2799da372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33156)

  Установите свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33156):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_text(input_element input_text)
  ```

  **Реализация C:** [html_script_element.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-272)

  Источник: [html_script_element.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-265) · [html_script_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:33147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed7a68525e8bfe1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33132)

  **Форма вызова [`dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33132):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-193) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:33125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33125)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8035f33ac346d87f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33581)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33581):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_style_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-193)

  Источник: [html_style_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-186) · [html_style_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33572)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a953227ae1c3ade5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L33593)

  **Форма вызова [`dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L33593):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-184) · [тело макроса: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-147)

  Источник: [html_style_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33586)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee8e0c707531e0a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33604)

  **Форма вызова [`dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33604):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-183) · [тело макроса: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-147)

  Источник: [html_style_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:33597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33597)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6dbfc8a4ece276c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33544)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33544):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_style_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-207)

  Источник: [html_style_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-200) · [html_style_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:33535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33535)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a126254fad832068).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L33556)

  **Форма вызова [`dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L33556):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-184) · [тело макроса: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-164)

  Источник: [html_style_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:33549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33549)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83a5eb617cd907ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33567)

  **Форма вызова [`dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33567):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-183) · [тело макроса: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-164)

  Источник: [html_style_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33560)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_89ed5f2db4086f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L35067)

  Получить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L35067):**

  ```lm2
  document\dom\libdom\dom_html_title_element_get_text(input_ele input_text)
  ```

  **Реализация C:** [html_title_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-157)

  Источник: [html_title_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-150) · [html_title_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:35058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35058)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_69e11e43ba218a39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L35053)

  Установить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L35053):**

  ```lm2
  document\dom\libdom\dom_html_title_element_set_text(input_ele input_text)
  ```

  **Реализация C:** [html_title_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-170)

  Источник: [html_title_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-163) · [html_title_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:35044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35044)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7bc11c7bdbc4f44a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L37182)

  Создать узел документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, или если ::qname имеет префикс и ::namespace — NULL, или если ::qname — NULL и ::namespace — не NULL, или если ::qname имеет префикс "xml" и ::namespace не "http://www.w3.org/XML/1998/namespace", или если ::impl не поддерживает функцию "XML" и ::namespace не NULL,
  DOM_WRONG_DOCUMENT_ERR    if ::doctype уже используется в документе или если он не был создан ::impl, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает эту функцию "XML" и язык, представленный через Document, не поддерживают namespace XML.

  На документ будет сделана ссылка, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на документ после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L37182):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
  ```

  **Реализация C:** [implementation.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-153)

  Источник: [implementation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-123) · [implementation.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:37156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37156)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f40c68b8b1831ab1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L28119)

  Создайте узел type документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает функцию "XML", а язык, предоставляемый через Document, не поддерживает namespace XML.

  Будет ссылка на тип документа, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на тип документа после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L28119):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
  ```

  **Реализация C:** [implementation.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-60)

  Источник: [implementation.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-41) · [implementation.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4488c29556c01d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L28169)

  Получить специализированный object, реализующий указанную функцию и версию.

  **Результат:** DOM_NO_ERR.

  Любая memory, выделенная этим вызовом, должна быть выделена с использованием предоставленной function (де)распределения memory.

  **Форма вызова [`dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L28169):**

  ```lm2
  document\dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
  ```

  **Реализация C:** [implementation.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-286)

  Источник: [implementation.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-274) · [implementation.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:28158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28158)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a9a5c73b94d1466f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L28153)

  Проверьте, реализует ли реализация DOM определенную функцию и версию.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L28153):**

  ```lm2
  document\dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
  ```

  **Реализация C:** [implementation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-30)

  Источник: [implementation.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-21) · [implementation.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:28143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28143)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57c64d260f55ed06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L37017)

  **Форма вызова [`dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L37017):**

  ```lm2
  document\dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:37006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37006)

  Источник: [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:37006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37006) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:37006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37006)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d8e780256e6cb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:466 (libdom: dom_node_compare_document_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:37006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37006)

- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L36885)

  **Форма вызова [`dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L36885):**

  ```lm2
  document\dom\libdom\dom_node_get_owner_document(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

  Источник: [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b110d6b32efc671e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:319 (libdom: dom_node_get_owner_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
