# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.dom`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document.dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L34096)

  **Форма вызова [`dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L34096):**

  ```lm2
  document.dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
  ```

  **Реализация в заголовке:** [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-230) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34086)

  Источник: [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-230) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34086) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34086)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddc4f6b345b30f69).

  <a id="reading-method-capi_ddc4f6b345b30f69"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34045)

  **Форма вызова [`dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34045):**

  ```lm2
  document.dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-288) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34033)

  Источник: [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-288) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34033) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34033)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2028d0e47ba53fb).

  <a id="reading-method-capi_a2028d0e47ba53fb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L34112)

  **Форма вызова [`dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L34112):**

  ```lm2
  document.dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-205) · [LMX adapter: document.lm2:34101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34101)

  Источник: [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-205) · [LMX adapter: document.lm2:34101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34101) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8bd5fdfe3b73597a).

  <a id="reading-method-capi_8bd5fdfe3b73597a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L34127)

  **Форма вызова [`dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L34127):**

  ```lm2
  document.dom\libdom\dom_document_create_comment(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-194) · [LMX adapter: document.lm2:34117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34117)

  Источник: [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-194) · [LMX adapter: document.lm2:34117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34117) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_98fc7a2ee51d86b5).

  <a id="reading-method-capi_98fc7a2ee51d86b5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L34300)

  **Форма вызова [`dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L34300):**

  ```lm2
  document.dom\libdom\dom_document_create_document_fragment(input_doc input_result)
  ```

  <a id="worked-capi_9b60990a77d2353f"></a>
  **Пример на LMX · `dom_document_create_document_fragment`**

  Вызовем `dom_document_create_document_fragment` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_create_document_fragment(doc givenResult)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-172) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34291)

  Источник: [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-172) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34291) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34291)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b60990a77d2353f).

  <a id="reading-method-capi_9b60990a77d2353f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L34159)

  **Форма вызова [`dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L34159):**

  ```lm2
  document.dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
  ```

  **Реализация в заголовке:** [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-161) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34147)

  Источник: [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-161) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34147) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1851bbb85c0840cf).

  <a id="reading-method-capi_1851bbb85c0840cf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L34063)

  **Форма вызова [`dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L34063):**

  ```lm2
  document.dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-275) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34050)

  Источник: [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-275) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34050) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34050)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f247e4be0e7e1059).

  <a id="reading-method-capi_f247e4be0e7e1059"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L34175)

  **Форма вызова [`dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L34175):**

  ```lm2
  document.dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
  ```

  **Реализация в заголовке:** [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-241) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34164)

  Источник: [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-241) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34164) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4263f8b82ae56667).

  <a id="reading-method-capi_4263f8b82ae56667"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34028)

  **Форма вызова [`dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34028):**

  ```lm2
  document.dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-216) · [LMX adapter: document.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34016)

  Источник: [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-216) · [LMX adapter: document.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34016) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6e868d2ac76a12).

  <a id="reading-method-capi_2d6e868d2ac76a12"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L34206)

  **Форма вызова [`dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L34206):**

  ```lm2
  document.dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
  ```

  **Реализация в заголовке:** [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-183) · [LMX adapter: document.lm2:34196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34196)

  Источник: [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-183) · [LMX adapter: document.lm2:34196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34196) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_71d1970be4014ea5).

  <a id="reading-method-capi_71d1970be4014ea5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document.dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L34384)

  **Форма вызова [`dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L34384):**

  ```lm2
  document.dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
  ```

  **Реализация в заголовке:** [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-415) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34372)

  Источник: [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-415) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34372) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34372)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f653a5e9efb81b41).

  <a id="reading-method-capi_f653a5e9efb81b41"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L34143)

  **Форма вызова [`dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L34143):**

  ```lm2
  document.dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
  ```

  **Реализация в заголовке:** [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-312) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34132)

  Источник: [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-312) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34132) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34132)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c598ba829fec7a78).

  <a id="reading-method-capi_c598ba829fec7a78"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34191)

  **Форма вызова [`dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34191):**

  ```lm2
  document.dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
  ```

  **Реализация в заголовке:** [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-253) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34180)

  Источник: [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-253) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34180) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3678ac13be0273d7).

  <a id="reading-method-capi_3678ac13be0273d7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34081)

  **Форма вызова [`dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34081):**

  ```lm2
  document.dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-300) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34068)

  Источник: [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-300) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34068) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34068)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b33e7599c79e20e).

  <a id="reading-method-capi_1b33e7599c79e20e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L34346)

  **Форма вызова [`dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L34346):**

  ```lm2
  document.dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
  ```

  **Реализация в заголовке:** [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-265) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34332)

  Источник: [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-265) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34332) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7204e295937a1fcf).

  <a id="reading-method-capi_7204e295937a1fcf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L35962)

  **Форма вызова [`dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L35962):**

  ```lm2
  document.dom\libdom\dom_document_normalize(input_doc)
  ```

  <a id="worked-capi_ebbf5e7047cfd6d0"></a>
  **Пример на LMX · `dom_document_normalize`**

  Вызовем `dom_document_normalize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_normalize(doc)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-433) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35956)

  Источник: [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-433) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35956) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35956)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebbf5e7047cfd6d0).

  <a id="reading-method-capi_ebbf5e7047cfd6d0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L34367)

  **Форма вызова [`dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L34367):**

  ```lm2
  document.dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
  ```

  **Реализация в заголовке:** [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-440) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34351)

  Источник: [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-440) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34351) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34351)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b157ca2889c79eee).

  <a id="reading-method-capi_b157ca2889c79eee"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document.dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L34313)

  **Форма вызова [`dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L34313):**

  ```lm2
  document.dom\libdom\dom_document_get_doctype(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-133) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34305)

  Источник: [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-133) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34305) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34305)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0fada98327dd9abe).

  <a id="reading-method-capi_0fada98327dd9abe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L34327)

  **Форма вызова [`dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L34327):**

  ```lm2
  document.dom\libdom\dom_document_get_document_element(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-151) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34318)

  Источник: [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-151) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34318) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bf897f0e0832027).

  <a id="reading-method-capi_1bf897f0e0832027"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L34286)

  **Форма вызова [`dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L34286):**

  ```lm2
  document.dom\libdom\dom_document_get_dom_config(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-424) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34278)

  Источник: [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-424) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34278) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34278)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9ee7995830edae0).

  <a id="reading-method-capi_c9ee7995830edae0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L34239)

  **Форма вызова [`dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L34239):**

  ```lm2
  document.dom\libdom\dom_document_get_implementation(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-142) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34231)

  Источник: [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-142) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34231) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34231)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cae7e7e37a15303e).

  <a id="reading-method-capi_cae7e7e37a15303e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26786)

  **Форма вызова [`dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26786):**

  ```lm2
  document.dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-453) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26778)

  Источник: [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-453) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26778) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26778)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1ebfcbe4a5ad8a3).

  <a id="reading-method-capi_a1ebfcbe4a5ad8a3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34219)

  **Форма вызова [`dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34219):**

  ```lm2
  document.dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-377) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211)

  Источник: [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-377) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6efa0295ddc79b0e).

  <a id="reading-method-capi_6efa0295ddc79b0e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L34259)

  **Форма вызова [`dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L34259):**

  ```lm2
  document.dom\libdom\dom_document_get_uri(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-397) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  Источник: [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-397) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_255d1a837001c499).

  <a id="reading-method-capi_255d1a837001c499"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L34266)

  **Форма вызова [`dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L34266):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-332) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  Источник: [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-332) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b67da83fdb406b51).

  <a id="reading-method-capi_b67da83fdb406b51"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34226)

  **Форма вызова [`dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34226):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-341) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211)

  Источник: [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-341) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8400e25db2c1d57).

  <a id="reading-method-capi_b8400e25db2c1d57"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34273)

  **Форма вызова [`dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34273):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_version(input_doc input_result)
  ```

  <a id="worked-capi_67077679e279ca23"></a>
  **Пример на LMX · `dom_document_get_xml_version`**

  Вызовем `dom_document_get_xml_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_get_xml_version(doc givenResult)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-359) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  Источник: [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-359) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67077679e279ca23).

  <a id="reading-method-capi_67077679e279ca23"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26773)

  **Форма вызова [`dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26773):**

  ```lm2
  document.dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
  ```

  **Реализация в заголовке:** [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-462) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26765)

  Источник: [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-462) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26765) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26765)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d9925e1343040494).

  <a id="reading-method-capi_d9925e1343040494"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L33986)

  **Форма вызова [`dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L33986):**

  ```lm2
  document.dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
  ```

  **Реализация в заголовке:** [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-387) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33978)

  Источник: [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-387) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33978) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33978)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e118e5a4d721a82e).

  <a id="reading-method-capi_e118e5a4d721a82e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L33999)

  **Форма вызова [`dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L33999):**

  ```lm2
  document.dom\libdom\dom_document_set_uri(input_doc input_uri)
  ```

  **Реализация в заголовке:** [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-406) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33991)

  Источник: [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-406) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33991) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33991)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d4ea939e7bf0e3f1).

  <a id="reading-method-capi_d4ea939e7bf0e3f1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L33974)

  **Форма вызова [`dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L33974):**

  ```lm2
  document.dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
  ```

  **Реализация в заголовке:** [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-350) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33966)

  Источник: [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-350) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33966) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33966)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3d47652c366015f).

  <a id="reading-method-capi_a3d47652c366015f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34011)

  **Форма вызова [`dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34011):**

  ```lm2
  document.dom\libdom\dom_document_set_xml_version(input_doc input_version)
  ```

  **Реализация в заголовке:** [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-368) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34003)

  Источник: [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-368) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34003) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a7ceae207b74be8).

  <a id="reading-method-capi_2a7ceae207b74be8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L34431)

  **Форма вызова [`dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L34431):**

  ```lm2
  document.dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-51) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34423)

  Источник: [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-51) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34423)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cc7b6e4246aa76e).

  <a id="reading-method-capi_2cc7b6e4246aa76e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L34397)

  **Форма вызова [`dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L34397):**

  ```lm2
  document.dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-93) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  Источник: [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-93) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed9678d10db7a547).

  <a id="reading-method-capi_ed9678d10db7a547"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L34404)

  **Форма вызова [`dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L34404):**

  ```lm2
  document.dom\libdom\dom_document_type_get_name(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-42) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  Источник: [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-42) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e3dc42a6f6df72fa).

  <a id="reading-method-capi_e3dc42a6f6df72fa"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L34438)

  **Форма вызова [`dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L34438):**

  ```lm2
  document.dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-61) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34423)

  Источник: [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-61) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34423)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a73cc3ddfe24f92d).

  <a id="reading-method-capi_a73cc3ddfe24f92d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L34411)

  **Форма вызова [`dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L34411):**

  ```lm2
  document.dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-71) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  Источник: [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-71) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5833d6487a7f1125).

  <a id="reading-method-capi_5833d6487a7f1125"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L34418)

  **Форма вызова [`dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L34418):**

  ```lm2
  document.dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
  ```

  **Реализация в заголовке:** [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-82) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  Источник: [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=ru#line-82) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34389)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee51f25d9647870c).

  <a id="reading-method-capi_ee51f25d9647870c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L35707)

  **Форма вызова [`dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L35707):**

  ```lm2
  document.dom\libdom\dom_html_document_close(input_doc)
  ```

  **Реализация в заголовке:** [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-207) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35702)

  Источник: [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-207) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35702)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6042ca4a9a953a).

  <a id="reading-method-capi_2d6042ca4a9a953a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L28361)

  **Форма вызова [`dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L28361):**

  ```lm2
  document.dom\libdom\dom_html_document_get_body(input_doc input_body)
  ```

  **Реализация в заголовке:** [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-110) · [LMX adapter: document.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28354)

  Источник: [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-110) · [LMX adapter: document.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28354)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d95ac8aa64b198).

  <a id="reading-method-capi_56d95ac8aa64b198"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28269)

  **Форма вызова [`dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28269):**

  ```lm2
  document.dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
  ```

  **Реализация в заголовке:** [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-180) · [LMX adapter: document.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28262)

  Источник: [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-180) · [LMX adapter: document.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28262)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b34e55e1ee395d36).

  <a id="reading-method-capi_b34e55e1ee395d36"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28280)

  **Форма вызова [`dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28280):**

  ```lm2
  document.dom\libdom\dom_html_document_get_domain(input_doc input_domain)
  ```

  **Реализация в заголовке:** [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-92) · [LMX adapter: document.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28273)

  Источник: [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-92) · [LMX adapter: document.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a71fc049f61d4f06).

  <a id="reading-method-capi_a71fc049f61d4f06"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28257)

  **Форма вызова [`dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28257):**

  ```lm2
  document.dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
  ```

  **Реализация в заголовке:** [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-234) · [LMX adapter: document.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28248)

  Источник: [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-234) · [LMX adapter: document.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28248) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1a0b65d6f670348a).

  <a id="reading-method-capi_1a0b65d6f670348a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L28349)

  **Форма вызова [`dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L28349):**

  ```lm2
  document.dom\libdom\dom_html_document_get_links(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-150) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  Источник: [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-150) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7f1e860cde6bd7b).

  <a id="reading-method-capi_c7f1e860cde6bd7b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28291)

  **Форма вызова [`dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28291):**

  ```lm2
  document.dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
  ```

  **Реализация в заголовке:** [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-83) · [LMX adapter: document.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28284)

  Источник: [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-83) · [LMX adapter: document.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28284)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c31774732d48d57b).

  <a id="reading-method-capi_c31774732d48d57b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28302)

  **Форма вызова [`dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28302):**

  ```lm2
  document.dom\libdom\dom_html_document_get_title(input_doc input_title)
  ```

  **Реализация в заголовке:** [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-65) · [LMX adapter: document.lm2:28295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28295)

  Источник: [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-65) · [LMX adapter: document.lm2:28295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28295)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2266bd3d818feb4f).

  <a id="reading-method-capi_2266bd3d818feb4f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28313)

  **Форма вызова [`dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28313):**

  ```lm2
  document.dom\libdom\dom_html_document_get_url(input_doc input_url)
  ```

  **Реализация в заголовке:** [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-101) · [LMX adapter: document.lm2:28306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28306)

  Источник: [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-101) · [LMX adapter: document.lm2:28306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_40974c8e2e7ba94e).

  <a id="reading-method-capi_40974c8e2e7ba94e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L35712)

  **Форма вызова [`dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L35712):**

  ```lm2
  document.dom\libdom\dom_html_document_open(input_doc)
  ```

  **Реализация в заголовке:** [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-199) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35702)

  Источник: [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-199) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35702)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_79a280436ef449d3).

  <a id="reading-method-capi_79a280436ef449d3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L28373)

  **Форма вызова [`dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L28373):**

  ```lm2
  document.dom\libdom\dom_html_document_set_body(input_doc input_body)
  ```

  **Реализация в заголовке:** [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-120) · [LMX adapter: document.lm2:28366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28366)

  Источник: [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-120) · [LMX adapter: document.lm2:28366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28366)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_745ecf98400d488e).

  <a id="reading-method-capi_745ecf98400d488e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L28215)

  **Форма вызова [`dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L28215):**

  ```lm2
  document.dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
  ```

  **Реализация в заголовке:** [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-189) · [LMX adapter: document.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28208)

  Источник: [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-189) · [LMX adapter: document.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28208)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd5438b90f324930).

  <a id="reading-method-capi_cd5438b90f324930"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28243)

  **Форма вызова [`dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28243):**

  ```lm2
  document.dom\libdom\dom_html_document_set_title(input_doc input_title)
  ```

  **Реализация в заголовке:** [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-74) · [LMX adapter: document.lm2:28236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28236)

  Источник: [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-74) · [LMX adapter: document.lm2:28236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28236)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d593904c4ce769ef).

  <a id="reading-method-capi_d593904c4ce769ef"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L28226)

  **Форма вызова [`dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L28226):**

  ```lm2
  document.dom\libdom\dom_html_document_write(input_doc input_text)
  ```

  **Реализация в заголовке:** [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-216) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28219)

  Источник: [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-216) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28219) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83eaad055c43b203).

  <a id="reading-method-capi_83eaad055c43b203"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L28232)

  **Форма вызова [`dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L28232):**

  ```lm2
  document.dom\libdom\dom_html_document_writeln(input_doc input_text)
  ```

  **Реализация в заголовке:** [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-225) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28219)

  Источник: [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-225) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28219) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d22767131226816).

  <a id="reading-method-capi_8d22767131226816"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document.dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27642)

  **Форма вызова [`dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27642):**

  ```lm2
  document.dom\libdom\dom_html_base_element_get_href(input_element input_href)
  ```

  **Реализация через макрос:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-183) · [тело макроса: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-146)

  Источник: [html_base_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:27635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27635)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19dd6a0c35ae7ec1).

  <a id="reading-method-capi_19dd6a0c35ae7ec1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27653)

  **Форма вызова [`dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27653):**

  ```lm2
  document.dom\libdom\dom_html_base_element_get_target(input_element input_target)
  ```

  **Реализация через макрос:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-184) · [тело макроса: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-146)

  Источник: [html_base_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27646)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1408a9bad95dd18c).

  <a id="reading-method-capi_1408a9bad95dd18c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27619)

  **Форма вызова [`dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27619):**

  ```lm2
  document.dom\libdom\dom_html_base_element_set_href(input_element input_href)
  ```

  **Реализация через макрос:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-183) · [тело макроса: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-163)

  Источник: [html_base_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27612)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a409fd6f1294959).

  <a id="reading-method-capi_4a409fd6f1294959"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27630)

  **Форма вызова [`dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27630):**

  ```lm2
  document.dom\libdom\dom_html_base_element_set_target(input_element input_target)
  ```

  **Реализация через макрос:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-184) · [тело макроса: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=ru#line-163)

  Источник: [html_base_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_53d5854f8f5e6929).

  <a id="reading-method-capi_53d5854f8f5e6929"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27808)

  **Форма вызова [`dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27808):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
  ```

  **Реализация через макрос:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-185) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-16) · [LMX adapter: document.lm2:27801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27801)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7e1039fad3743f41).

  <a id="reading-method-capi_7e1039fad3743f41"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27819)

  **Форма вызова [`dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27819):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_background(input_ele input_background)
  ```

  **Реализация через макрос:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-186) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-28) · [LMX adapter: document.lm2:27812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27812)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bba7c04a10b3d898).

  <a id="reading-method-capi_bba7c04a10b3d898"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27830)

  **Форма вызова [`dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27830):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
  ```

  **Реализация через макрос:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-187) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-34) · [LMX adapter: document.lm2:27823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27823)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94aed3daebf1b13f).

  <a id="reading-method-capi_94aed3daebf1b13f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27841)

  **Форма вызова [`dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27841):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_link(input_ele input_link)
  ```

  **Реализация через макрос:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-188) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-40) · [LMX adapter: document.lm2:27834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27834)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72fd89a7a796a468).

  <a id="reading-method-capi_72fd89a7a796a468"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27852)

  **Форма вызова [`dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27852):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_text(input_ele input_text)
  ```

  **Реализация через макрос:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-189) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-46) · [LMX adapter: document.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27845)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b78e80036c8c3c9a).

  <a id="reading-method-capi_b78e80036c8c3c9a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27863)

  **Форма вызова [`dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27863):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
  ```

  **Реализация через макрос:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-190) · [тело макроса: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-148)

  Источник: [html_body_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_457ba65d8a110718).

  <a id="reading-method-capi_457ba65d8a110718"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27741)

  **Форма вызова [`dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27741):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
  ```

  **Реализация через макрос:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-185) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:27734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27734)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e32b466b0a75950).

  <a id="reading-method-capi_8e32b466b0a75950"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27752)

  **Форма вызова [`dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27752):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_background(input_ele input_background)
  ```

  **Реализация через макрос:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-186) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-31) · [LMX adapter: document.lm2:27745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27745)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f0ae64158fb7d9).

  <a id="reading-method-capi_f2f0ae64158fb7d9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27763)

  **Форма вызова [`dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27763):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
  ```

  **Реализация через макрос:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-187) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-37) · [LMX adapter: document.lm2:27756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27756)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46dffe23a80333bc).

  <a id="reading-method-capi_46dffe23a80333bc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27774)

  **Форма вызова [`dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27774):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_link(input_ele input_link)
  ```

  **Реализация через макрос:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-188) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-43) · [LMX adapter: document.lm2:27767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27767)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2258a054e7af04dd).

  <a id="reading-method-capi_2258a054e7af04dd"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27785)

  **Форма вызова [`dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27785):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_text(input_ele input_text)
  ```

  **Реализация через макрос:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-189) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-49) · [LMX adapter: document.lm2:27778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27778)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_edf560074a2de5c1).

  <a id="reading-method-capi_edf560074a2de5c1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27796)

  **Форма вызова [`dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27796):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
  ```

  **Реализация через макрос:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-190) · [тело макроса: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=ru#line-165)

  Источник: [html_body_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:27789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27789)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7581ab1f1024b9db).

  <a id="reading-method-capi_7581ab1f1024b9db"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L34861)

  **Форма вызова [`dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L34861):**

  ```lm2
  document.dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
  ```

  **Реализация в заголовке:** [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-129) · [LMX adapter: document.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34853)

  Источник: [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-129) · [LMX adapter: document.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34853)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d7b89e1938a1080).

  <a id="reading-method-capi_5d7b89e1938a1080"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L34873)

  **Форма вызова [`dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L34873):**

  ```lm2
  document.dom\libdom\dom_html_element_get_dir(input_element input_dir)
  ```

  **Реализация в заголовке:** [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-111) · [LMX adapter: document.lm2:34865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34865)

  Источник: [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-111) · [LMX adapter: document.lm2:34865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34865)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f8ab384c83a01a9).

  <a id="reading-method-capi_5f8ab384c83a01a9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L34885)

  **Форма вызова [`dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L34885):**

  ```lm2
  document.dom\libdom\dom_html_element_get_id(input_element input_id)
  ```

  **Реализация в заголовке:** [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:34877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34877)

  Источник: [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:34877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34877)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc529c4d165a2d3).

  <a id="reading-method-capi_efc529c4d165a2d3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L34897)

  **Форма вызова [`dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L34897):**

  ```lm2
  document.dom\libdom\dom_html_element_get_lang(input_element input_lang)
  ```

  **Реализация в заголовке:** [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-93) · [LMX adapter: document.lm2:34889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34889)

  Источник: [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-93) · [LMX adapter: document.lm2:34889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34889)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cea6d9c57a485848).

  <a id="reading-method-capi_cea6d9c57a485848"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L26657)

  **Форма вызова [`dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L26657):**

  ```lm2
  document.dom\libdom\dom_html_element_get_tag_type(input_element input_type)
  ```

  **Реализация в заголовке:** [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-149) · [LMX adapter: document.lm2:26649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26649)

  Источник: [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-149) · [LMX adapter: document.lm2:26649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26649)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_838ea88fa33e7c3f).

  <a id="reading-method-capi_838ea88fa33e7c3f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L34909)

  **Форма вызова [`dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L34909):**

  ```lm2
  document.dom\libdom\dom_html_element_get_title(input_element input_title)
  ```

  **Реализация в заголовке:** [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:34901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34901)

  Источник: [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:34901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34901)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0b3157715cea927).

  <a id="reading-method-capi_b0b3157715cea927"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L34800)

  **Форма вызова [`dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L34800):**

  ```lm2
  document.dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
  ```

  **Реализация в заголовке:** [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-139) · [LMX adapter: document.lm2:34792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34792)

  Источник: [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-139) · [LMX adapter: document.lm2:34792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34792)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8c84e56bda071e8f).

  <a id="reading-method-capi_8c84e56bda071e8f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L34812)

  **Форма вызова [`dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L34812):**

  ```lm2
  document.dom\libdom\dom_html_element_set_dir(input_element input_dir)
  ```

  **Реализация в заголовке:** [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-120) · [LMX adapter: document.lm2:34804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34804)

  Источник: [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-120) · [LMX adapter: document.lm2:34804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34804)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faa5bbbf4169e4b6).

  <a id="reading-method-capi_faa5bbbf4169e4b6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L34824)

  **Форма вызова [`dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L34824):**

  ```lm2
  document.dom\libdom\dom_html_element_set_id(input_element input_id)
  ```

  **Реализация в заголовке:** [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:34816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34816)

  Источник: [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:34816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34816)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c511003290f86e7d).

  <a id="reading-method-capi_c511003290f86e7d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L34836)

  **Форма вызова [`dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L34836):**

  ```lm2
  document.dom\libdom\dom_html_element_set_lang(input_element input_lang)
  ```

  **Реализация в заголовке:** [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-102) · [LMX adapter: document.lm2:34828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34828)

  Источник: [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-102) · [LMX adapter: document.lm2:34828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34828)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8988dd36e8f1fde).

  <a id="reading-method-capi_b8988dd36e8f1fde"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L34848)

  **Форма вызова [`dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L34848):**

  ```lm2
  document.dom\libdom\dom_html_element_set_title(input_element input_title)
  ```

  **Реализация в заголовке:** [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-84) · [LMX adapter: document.lm2:34840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34840)

  Источник: [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=ru#line-84) · [LMX adapter: document.lm2:34840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34840)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a359cd288f3e06b).

  <a id="reading-method-capi_2a359cd288f3e06b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L34933)

  **Форма вызова [`dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L34933):**

  ```lm2
  document.dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
  ```

  **Реализация C:** [html_head_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=ru#line-146)

  Источник: [html_head_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=ru#line-15) · [LMX adapter: document.lm2:34926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34926)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c6774ccef3fffde).

  <a id="reading-method-capi_4c6774ccef3fffde"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L34921)

  **Форма вызова [`dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L34921):**

  ```lm2
  document.dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
  ```

  **Реализация C:** [html_head_element.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=ru#line-161)

  Источник: [html_head_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:34914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34914)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85027bce02526144).

  <a id="reading-method-capi_85027bce02526144"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L34957)

  **Форма вызова [`dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L34957):**

  ```lm2
  document.dom\libdom\dom_html_html_element_get_version(input_element input_version)
  ```

  <a id="worked-capi_7b6dee0ec45cb7dc"></a>
  **Пример на LMX · `dom_html_html_element_get_version`**

  Вызовем `dom_html_html_element_get_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_html_element_get_version(element version)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_html_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=ru#line-147)

  Источник: [html_html_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=ru#line-15) · [LMX adapter: document.lm2:34950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b6dee0ec45cb7dc).

  <a id="reading-method-capi_7b6dee0ec45cb7dc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L34945)

  **Форма вызова [`dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L34945):**

  ```lm2
  document.dom\libdom\dom_html_html_element_set_version(input_element input_version)
  ```

  **Реализация C:** [html_html_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=ru#line-162)

  Источник: [html_html_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:34938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34938)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e2c650457db8d7ed).

  <a id="reading-method-capi_e2c650457db8d7ed"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30412)

  **Форма вызова [`dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30412):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
  ```

  **Реализация через макрос:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-181) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-15) · [LMX adapter: document.lm2:30405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30405)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5af734f40497c23d).

  <a id="reading-method-capi_5af734f40497c23d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30423)

  **Форма вызова [`dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30423):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
  ```

  **Реализация через макрос:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-182) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:30416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30416)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_004bc4421db0f779).

  <a id="reading-method-capi_004bc4421db0f779"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30434)

  **Форма вызова [`dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30434):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-183) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:30427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30427)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdca6dab67646a).

  <a id="reading-method-capi_7cbdca6dab67646a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30445)

  **Форма вызова [`dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30445):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
  ```

  **Реализация через макрос:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-184) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30438)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_eb3171381a113d44).

  <a id="reading-method-capi_eb3171381a113d44"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30367)

  **Форма вызова [`dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30367):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
  ```

  **Реализация через макрос:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-181) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:30360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30360)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c119d16d02f9cb56).

  <a id="reading-method-capi_c119d16d02f9cb56"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30378)

  **Форма вызова [`dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30378):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
  ```

  **Реализация через макрос:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-182) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64cab9d07cabad98).

  <a id="reading-method-capi_64cab9d07cabad98"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30389)

  **Форма вызова [`dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30389):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-183) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:30382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30382)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_25f46a2611f526b8).

  <a id="reading-method-capi_25f46a2611f526b8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30400)

  **Форма вызова [`dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30400):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
  ```

  **Реализация через макрос:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-184) · [тело макроса: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=ru#line-146)

  Источник: [html_meta_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30393)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f8d1c4c5877f752).

  <a id="reading-method-capi_6f8d1c4c5877f752"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31560)

  Получить асинхронное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31560):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_async(input_ele input_async)
  ```

  **Реализация C:** [html_script_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-230)

  Источник: [html_script_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-223) · [html_script_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:31551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31551)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_14d70a3053cc4998).

  <a id="reading-method-capi_14d70a3053cc4998"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31585)

  **Форма вызова [`dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31585):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-191) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:31578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31578)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_140eb60c24f406d1).

  <a id="reading-method-capi_140eb60c24f406d1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31573)

  Получить свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31573):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
  ```

  **Реализация C:** [html_script_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-202)

  Источник: [html_script_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-195) · [html_script_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:31564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31564)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d91acd652e37defc).

  <a id="reading-method-capi_d91acd652e37defc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31477)

  Чтение flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31477):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
  ```

  **Реализация C:** [html_script_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-286)

  Источник: [html_script_element.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-279) · [html_script_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31468)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bebd2df0553fb1a).

  <a id="reading-method-capi_0bebd2df0553fb1a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31629)

  **Форма вызова [`dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31629):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
  ```

  **Реализация через макрос:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-189) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:31622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31622)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2efbf7ca99e61e2e).

  <a id="reading-method-capi_2efbf7ca99e61e2e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31596)

  **Форма вызова [`dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31596):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_src(input_ele input_src)
  ```

  **Реализация через макрос:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-192) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-69) · [LMX adapter: document.lm2:31589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31589)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c1a785346584cae6).

  <a id="reading-method-capi_c1a785346584cae6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31642)

  Получить свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31642):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_text(input_element input_text)
  ```

  **Реализация C:** [html_script_element.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-258)

  Источник: [html_script_element.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-251) · [html_script_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:31633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31633)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a18aef44e8a5188b).

  <a id="reading-method-capi_a18aef44e8a5188b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31607)

  **Форма вызова [`dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31607):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-193) · [тело макроса: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-152)

  Источник: [html_script_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:31600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31600)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35b32f9fbc35b974).

  <a id="reading-method-capi_35b32f9fbc35b974"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31450)

  Установите свойство async

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31450):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_async(input_ele input_async)
  ```

  **Реализация C:** [html_script_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-244)

  Источник: [html_script_element.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-237) · [html_script_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:31441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31441)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d7db2515ec738fa).

  <a id="reading-method-capi_9d7db2515ec738fa"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31489)

  **Форма вызова [`dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31489):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-191) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:31482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31482)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31d803238e17a5d8).

  <a id="reading-method-capi_31d803238e17a5d8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31463)

  Установите свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31463):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
  ```

  **Реализация C:** [html_script_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-216)

  Источник: [html_script_element.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-209) · [html_script_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:31454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31454)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12478cd0f63b29a0).

  <a id="reading-method-capi_12478cd0f63b29a0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31436)

  Установите flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31436):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
  ```

  **Реализация C:** [html_script_element.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-305)

  Источник: [html_script_element.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-298) · [html_script_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:31427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31427)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13bcd835af4136e3).

  <a id="reading-method-capi_13bcd835af4136e3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31533)

  **Форма вызова [`dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31533):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
  ```

  **Реализация через макрос:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-189) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:31526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31526)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d8ec4c56e86144ff).

  <a id="reading-method-capi_d8ec4c56e86144ff"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31511)

  **Форма вызова [`dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31511):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_src(input_ele input_src)
  ```

  **Реализация через макрос:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-192) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-72) · [LMX adapter: document.lm2:31504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31504)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d73bd2799da372).

  <a id="reading-method-capi_e9d73bd2799da372"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31546)

  Установите свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31546):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_text(input_element input_text)
  ```

  **Реализация C:** [html_script_element.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-272)

  Источник: [html_script_element.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-265) · [html_script_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:31537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31537)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed7a68525e8bfe1b).

  <a id="reading-method-capi_ed7a68525e8bfe1b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31522)

  **Форма вызова [`dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31522):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-193) · [тело макроса: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=ru#line-169)

  Источник: [html_script_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=ru#line-78) · [LMX adapter: document.lm2:31515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31515)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8035f33ac346d87f).

  <a id="reading-method-capi_8035f33ac346d87f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31971)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31971):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_style_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-193)

  Источник: [html_style_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-186) · [html_style_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:31962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31962)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a953227ae1c3ade5).

  <a id="reading-method-capi_a953227ae1c3ade5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31983)

  **Форма вызова [`dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31983):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-184) · [тело макроса: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-147)

  Источник: [html_style_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:31976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31976)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee8e0c707531e0a7).

  <a id="reading-method-capi_ee8e0c707531e0a7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31994)

  **Форма вызова [`dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31994):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-183) · [тело макроса: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-147)

  Источник: [html_style_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:31987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6dbfc8a4ece276c1).

  <a id="reading-method-capi_6dbfc8a4ece276c1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31934)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31934):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_style_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-207)

  Источник: [html_style_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-200) · [html_style_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:31925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31925)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a126254fad832068).

  <a id="reading-method-capi_a126254fad832068"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31946)

  **Форма вызова [`dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31946):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-184) · [тело макроса: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-164)

  Источник: [html_style_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:31939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31939)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83a5eb617cd907ac).

  <a id="reading-method-capi_83a5eb617cd907ac"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31957)

  **Форма вызова [`dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31957):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-183) · [тело макроса: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=ru#line-164)

  Источник: [html_style_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:31950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_89ed5f2db4086f3c).

  <a id="reading-method-capi_89ed5f2db4086f3c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33457)

  Получить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33457):**

  ```lm2
  document.dom\libdom\dom_html_title_element_get_text(input_ele input_text)
  ```

  **Реализация C:** [html_title_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-157)

  Источник: [html_title_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-150) · [html_title_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=ru#line-16) · [LMX adapter: document.lm2:33448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_69e11e43ba218a39).

  <a id="reading-method-capi_69e11e43ba218a39"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33443)

  Установить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33443):**

  ```lm2
  document.dom\libdom\dom_html_title_element_set_text(input_ele input_text)
  ```

  **Реализация C:** [html_title_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-170)

  Источник: [html_title_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=ru#line-163) · [html_title_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:33434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33434)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7bc11c7bdbc4f44a).

  <a id="reading-method-capi_7bc11c7bdbc4f44a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L35572)

  Создать узел документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, или если ::qname имеет префикс и ::namespace — NULL, или если ::qname — NULL и ::namespace — не NULL, или если ::qname имеет префикс "xml" и ::namespace не "http://www.w3.org/XML/1998/namespace", или если ::impl не поддерживает функцию "XML" и ::namespace не NULL,
  DOM_WRONG_DOCUMENT_ERR    if ::doctype уже используется в документе или если он не был создан ::impl, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает эту функцию "XML" и язык, представленный через Document, не поддерживают namespace XML.

  На документ будет сделана ссылка, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на документ после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L35572):**

  ```lm2
  document.dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
  ```

  **Реализация C:** [implementation.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-153)

  Источник: [implementation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-123) · [implementation.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-41) · [LMX adapter: document.lm2:35546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35546)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f40c68b8b1831ab1).

  <a id="reading-method-capi_f40c68b8b1831ab1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L26509)

  Создайте узел type документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает функцию "XML", а язык, предоставляемый через Document, не поддерживает namespace XML.

  Будет ссылка на тип документа, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на тип документа после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L26509):**

  ```lm2
  document.dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
  ```

  **Реализация C:** [implementation.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-60)

  Источник: [implementation.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-41) · [implementation.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-36) · [LMX adapter: document.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26495)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4488c29556c01d7a).

  <a id="reading-method-capi_4488c29556c01d7a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26559)

  Получить специализированный object, реализующий указанную функцию и версию.

  **Результат:** DOM_NO_ERR.

  Любая memory, выделенная этим вызовом, должна быть выделена с использованием предоставленной function (де)распределения memory.

  **Форма вызова [`dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26559):**

  ```lm2
  document.dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
  ```

  **Реализация C:** [implementation.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-286)

  Источник: [implementation.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-274) · [implementation.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-49) · [LMX adapter: document.lm2:26548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26548)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a9a5c73b94d1466f).

  <a id="reading-method-capi_a9a5c73b94d1466f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L26543)

  Проверьте, реализует ли реализация DOM определенную функцию и версию.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L26543):**

  ```lm2
  document.dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
  ```

  **Реализация C:** [implementation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-30)

  Источник: [implementation.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=ru#line-21) · [implementation.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=ru#line-32) · [LMX adapter: document.lm2:26533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26533)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57c64d260f55ed06).

  <a id="reading-method-capi_57c64d260f55ed06"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L35407)

  **Форма вызова [`dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L35407):**

  ```lm2
  document.dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-466) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35396)

  Источник: [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-466) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35396) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35396)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d8e780256e6cb9).

  <a id="reading-method-capi_56d8e780256e6cb9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L35275)

  **Форма вызова [`dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L35275):**

  ```lm2
  document.dom\libdom\dom_node_get_owner_document(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-319) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35266)

  Источник: [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-319) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35266) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35266)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b110d6b32efc671e).

  <a id="reading-method-capi_b110d6b32efc671e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
