# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L24451) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L25125)

  **Форма вызова [`dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L25125):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:230](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddc4f6b345b30f69).

- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25081)

  **Форма вызова [`dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25081):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2028d0e47ba53fb).

- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L25211)

  **Форма вызова [`dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L25211):**

  ```lm2
  document\dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8bd5fdfe3b73597a).

- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L25095)

  **Форма вызова [`dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L25095):**

  ```lm2
  document\dom\libdom\dom_document_create_comment(input_doc input_data input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:194](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_98fc7a2ee51d86b5).

- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L25051)

  **Форма вызова [`dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L25051):**

  ```lm2
  document\dom\libdom\dom_document_create_document_fragment(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:172](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b60990a77d2353f).

- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L25238)

  **Форма вызова [`dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L25238):**

  ```lm2
  document\dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1851bbb85c0840cf).

- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L25171)

  **Форма вызова [`dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L25171):**

  ```lm2
  document\dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f247e4be0e7e1059).

- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L25197)

  **Форма вызова [`dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L25197):**

  ```lm2
  document\dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4263f8b82ae56667).

- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L25111)

  **Форма вызова [`dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L25111):**

  ```lm2
  document\dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6e868d2ac76a12).

- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L25139)

  **Форма вызова [`dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L25139):**

  ```lm2
  document\dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:183](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_71d1970be4014ea5).

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L24981)

  **Форма вызова [`dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L24981):**

  ```lm2
  document\dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:415](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f653a5e9efb81b41).

- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L25225)

  **Форма вызова [`dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L25225):**

  ```lm2
  document\dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:312](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c598ba829fec7a78).

- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25065)

  **Форма вызова [`dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25065):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3678ac13be0273d7).

- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L25155)

  **Форма вызова [`dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L25155):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b33e7599c79e20e).

- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L24997)

  **Форма вызова [`dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L24997):**

  ```lm2
  document\dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7204e295937a1fcf).

- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L24502)

  **Форма вызова [`dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L24502):**

  ```lm2
  document\dom\libdom\dom_document_normalize(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebbf5e7047cfd6d0).

- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L25039)

  **Форма вызова [`dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L25039):**

  ```lm2
  document\dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b157ca2889c79eee).

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L25009)

  **Форма вызова [`dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L25009):**

  ```lm2
  document\dom\libdom\dom_document_get_doctype(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:133](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0fada98327dd9abe).

- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L24967)

  **Форма вызова [`dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L24967):**

  ```lm2
  document\dom\libdom\dom_document_get_document_element(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:151](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bf897f0e0832027).

- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L25021)

  **Форма вызова [`dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L25021):**

  ```lm2
  document\dom\libdom\dom_document_get_dom_config(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:424](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9ee7995830edae0).

- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L25183)

  **Форма вызова [`dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L25183):**

  ```lm2
  document\dom\libdom\dom_document_get_implementation(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cae7e7e37a15303e).

- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26493)

  **Форма вызова [`dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26493):**

  ```lm2
  document\dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:453](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1ebfcbe4a5ad8a3).

- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L25250)

  **Форма вызова [`dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L25250):**

  ```lm2
  document\dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:377](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6efa0295ddc79b0e).

- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L25297)

  **Форма вызова [`dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L25297):**

  ```lm2
  document\dom\libdom\dom_document_get_uri(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:397](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_255d1a837001c499).

- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L25303)

  **Форма вызова [`dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L25303):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b67da83fdb406b51).

- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L25256)

  **Форма вызова [`dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L25256):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:341](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8400e25db2c1d57).

- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L25309)

  **Форма вызова [`dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L25309):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_version(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67077679e279ca23).

- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26481)

  **Форма вызова [`dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26481):**

  ```lm2
  document\dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:462](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d9925e1343040494).

- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L24955)

  **Форма вызова [`dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L24955):**

  ```lm2
  document\dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:387](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e118e5a4d721a82e).

- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L25268)

  **Форма вызова [`dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L25268):**

  ```lm2
  document\dom\libdom\dom_document_set_uri(input_doc input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d4ea939e7bf0e3f1).

- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L24944)

  **Форма вызова [`dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L24944):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:350](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3d47652c366015f).

- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L25279)

  **Форма вызова [`dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L25279):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_version(input_doc input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a7ceae207b74be8).

- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L25351)

  **Форма вызова [`dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L25351):**

  ```lm2
  document\dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cc7b6e4246aa76e).

- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L25321)

  **Форма вызова [`dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L25321):**

  ```lm2
  document\dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed9678d10db7a547).

- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L25327)

  **Форма вызова [`dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L25327):**

  ```lm2
  document\dom\libdom\dom_document_type_get_name(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e3dc42a6f6df72fa).

- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L25357)

  **Форма вызова [`dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L25357):**

  ```lm2
  document\dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a73cc3ddfe24f92d).

- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L25333)

  **Форма вызова [`dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L25333):**

  ```lm2
  document\dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5833d6487a7f1125).

- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L25339)

  **Форма вызова [`dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L25339):**

  ```lm2
  document\dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [document_type.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee51f25d9647870c).

- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L33561)

  **Форма вызова [`dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L33561):**

  ```lm2
  document\dom\libdom\dom_html_document_close(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d6042ca4a9a953a).

- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L27949)

  **Форма вызова [`dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L27949):**

  ```lm2
  document\dom\libdom\dom_html_document_get_body(input_doc input_body)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d95ac8aa64b198).

- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28027)

  **Форма вызова [`dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28027):**

  ```lm2
  document\dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:180](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b34e55e1ee395d36).

- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28038)

  **Форма вызова [`dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28038):**

  ```lm2
  document\dom\libdom\dom_html_document_get_domain(input_doc input_domain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a71fc049f61d4f06).

- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28015)

  **Форма вызова [`dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28015):**

  ```lm2
  document\dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1a0b65d6f670348a).

- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L27937)

  **Форма вызова [`dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L27937):**

  ```lm2
  document\dom\libdom\dom_html_document_get_links(input_doc input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7f1e860cde6bd7b).

- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28049)

  **Форма вызова [`dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28049):**

  ```lm2
  document\dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c31774732d48d57b).

- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28060)

  **Форма вызова [`dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28060):**

  ```lm2
  document\dom\libdom\dom_html_document_get_title(input_doc input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2266bd3d818feb4f).

- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28071)

  **Форма вызова [`dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28071):**

  ```lm2
  document\dom\libdom\dom_html_document_get_url(input_doc input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_40974c8e2e7ba94e).

- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L33566)

  **Форма вызова [`dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L33566):**

  ```lm2
  document\dom\libdom\dom_html_document_open(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_79a280436ef449d3).

- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L27961)

  **Форма вызова [`dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L27961):**

  ```lm2
  document\dom\libdom\dom_html_document_set_body(input_doc input_body)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_745ecf98400d488e).

- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L27973)

  **Форма вызова [`dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L27973):**

  ```lm2
  document\dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:189](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd5438b90f324930).

- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28001)

  **Форма вызова [`dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28001):**

  ```lm2
  document\dom\libdom\dom_html_document_set_title(input_doc input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d593904c4ce769ef).

- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L27984)

  **Форма вызова [`dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L27984):**

  ```lm2
  document\dom\libdom\dom_html_document_write(input_doc input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83eaad055c43b203).

- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L27990)

  **Форма вызова [`dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L27990):**

  ```lm2
  document\dom\libdom\dom_html_document_writeln(input_doc input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_document.h:225](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d22767131226816).

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27344)

  **Форма вызова [`dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27344):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_href(input_element input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_base_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19dd6a0c35ae7ec1).

- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27355)

  **Форма вызова [`dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27355):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_target(input_element input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_base_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1408a9bad95dd18c).

- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27321)

  **Форма вызова [`dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27321):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_href(input_element input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_base_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a409fd6f1294959).

- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27332)

  **Форма вызова [`dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27332):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_target(input_element input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_base_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_53d5854f8f5e6929).

- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27506)

  **Форма вызова [`dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27506):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7e1039fad3743f41).

- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27517)

  **Форма вызова [`dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27517):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_background(input_ele input_background)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bba7c04a10b3d898).

- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27528)

  **Форма вызова [`dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27528):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94aed3daebf1b13f).

- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27539)

  **Форма вызова [`dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27539):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_link(input_ele input_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72fd89a7a796a468).

- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27550)

  **Форма вызова [`dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27550):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_text(input_ele input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b78e80036c8c3c9a).

- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27561)

  **Форма вызова [`dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27561):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_457ba65d8a110718).

- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27439)

  **Форма вызова [`dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27439):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e32b466b0a75950).

- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27450)

  **Форма вызова [`dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27450):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_background(input_ele input_background)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f0ae64158fb7d9).

- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27461)

  **Форма вызова [`dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27461):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46dffe23a80333bc).

- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27472)

  **Форма вызова [`dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27472):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_link(input_ele input_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2258a054e7af04dd).

- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27483)

  **Форма вызова [`dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27483):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_text(input_ele input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_edf560074a2de5c1).

- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27494)

  **Форма вызова [`dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27494):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_body_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7581ab1f1024b9db).

- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L25738)

  **Форма вызова [`dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L25738):**

  ```lm2
  document\dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d7b89e1938a1080).

- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L25749)

  **Форма вызова [`dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L25749):**

  ```lm2
  document\dom\libdom\dom_html_element_get_dir(input_element input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f8ab384c83a01a9).

- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L25760)

  **Форма вызова [`dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L25760):**

  ```lm2
  document\dom\libdom\dom_html_element_get_id(input_element input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc529c4d165a2d3).

- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L25771)

  **Форма вызова [`dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L25771):**

  ```lm2
  document\dom\libdom\dom_html_element_get_lang(input_element input_lang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cea6d9c57a485848).

- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L24715)

  **Форма вызова [`dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L24715):**

  ```lm2
  document\dom\libdom\dom_html_element_get_tag_type(input_element input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:149](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_838ea88fa33e7c3f).

- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L25782)

  **Форма вызова [`dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L25782):**

  ```lm2
  document\dom\libdom\dom_html_element_get_title(input_element input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0b3157715cea927).

- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L25682)

  **Форма вызова [`dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L25682):**

  ```lm2
  document\dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8c84e56bda071e8f).

- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L25693)

  **Форма вызова [`dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L25693):**

  ```lm2
  document\dom\libdom\dom_html_element_set_dir(input_element input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_faa5bbbf4169e4b6).

- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L25704)

  **Форма вызова [`dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L25704):**

  ```lm2
  document\dom\libdom\dom_html_element_set_id(input_element input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c511003290f86e7d).

- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L25715)

  **Форма вызова [`dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L25715):**

  ```lm2
  document\dom\libdom\dom_html_element_set_lang(input_element input_lang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8988dd36e8f1fde).

- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L25726)

  **Форма вызова [`dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L25726):**

  ```lm2
  document\dom\libdom\dom_html_element_set_title(input_element input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a359cd288f3e06b).

- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L25794)

  **Форма вызова [`dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L25794):**

  ```lm2
  document\dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_head_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c6774ccef3fffde).

- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L25806)

  **Форма вызова [`dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L25806):**

  ```lm2
  document\dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_head_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85027bce02526144).

- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L25818)

  **Форма вызова [`dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L25818):**

  ```lm2
  document\dom\libdom\dom_html_html_element_get_version(input_element input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_html_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b6dee0ec45cb7dc).

- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L25830)

  **Форма вызова [`dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L25830):**

  ```lm2
  document\dom\libdom\dom_html_html_element_set_version(input_element input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_html_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e2c650457db8d7ed).

- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30105)

  **Форма вызова [`dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30105):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5af734f40497c23d).

- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30116)

  **Форма вызова [`dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30116):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_004bc4421db0f779).

- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30127)

  **Форма вызова [`dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30127):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdca6dab67646a).

- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30138)

  **Форма вызова [`dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30138):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_eb3171381a113d44).

- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30060)

  **Форма вызова [`dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30060):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c119d16d02f9cb56).

- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Форма вызова [`dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64cab9d07cabad98).

- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30082)

  **Форма вызова [`dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30082):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_25f46a2611f526b8).

- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30093)

  **Форма вызова [`dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30093):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_meta_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f8d1c4c5877f752).

- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31169)

  Получить асинхронное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31169):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_async(input_ele input_async)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L223) · [html_script_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_14d70a3053cc4998).

- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31277)

  **Форма вызова [`dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31277):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_140eb60c24f406d1).

- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31182)

  Получить свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31182):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L195) · [html_script_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d91acd652e37defc).

- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31196)

  Чтение flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31196):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L279) · [html_script_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bebd2df0553fb1a).

- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31321)

  **Форма вызова [`dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31321):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2efbf7ca99e61e2e).

- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31288)

  **Форма вызова [`dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31288):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_src(input_ele input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c1a785346584cae6).

- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31334)

  Получить свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31334):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_text(input_element input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:251](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L251) · [html_script_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a18aef44e8a5188b).

- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31299)

  **Форма вызова [`dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31299):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35b32f9fbc35b974).

- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31128)

  Установите свойство async

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31128):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_async(input_ele input_async)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L237) · [html_script_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d7db2515ec738fa).

- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31208)

  **Форма вызова [`dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31208):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31d803238e17a5d8).

- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31141)

  Установите свойство отсрочки

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31141):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:209](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L209) · [html_script_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12478cd0f63b29a0).

- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31155)

  Установите flag внутреннего узла

  **Результат:** DOM_NO_ERR об успехе

  **Форма вызова [`dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31155):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:298](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L298) · [html_script_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13bcd835af4136e3).

- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31252)

  **Форма вызова [`dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31252):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d8ec4c56e86144ff).

- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31230)

  **Форма вызова [`dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31230):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_src(input_ele input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d73bd2799da372).

- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31265)

  Установите свойство текста

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31265):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_text(input_element input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L265) · [html_script_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ed7a68525e8bfe1b).

- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31241)

  **Форма вызова [`dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31241):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_script_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8035f33ac346d87f).

- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31640)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31640):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.c:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L186) · [html_style_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a953227ae1c3ade5).

- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31675)

  **Форма вызова [`dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31675):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_media(input_ele input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee8e0c707531e0a7).

- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31686)

  **Форма вызова [`dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31686):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6dbfc8a4ece276c1).

- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31626)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31626):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L200) · [html_style_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a126254fad832068).

- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31652)

  **Форма вызова [`dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31652):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_media(input_ele input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83a5eb617cd907ac).

- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31663)

  **Форма вызова [`dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31663):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_style_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_89ed5f2db4086f3c).

- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33149)

  Получить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33149):**

  ```lm2
  document\dom\libdom\dom_html_title_element_get_text(input_ele input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_title_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L150) · [html_title_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_69e11e43ba218a39).

- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33135)

  Установить текст заголовка

  **Результат:** DOM_NO_ERR в случае успеха, присваивается dom_exception в случае неудачи.

  **Форма вызова [`dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33135):**

  ```lm2
  document\dom\libdom\dom_html_title_element_set_text(input_ele input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_title_element.c:163](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L163) · [html_title_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7bc11c7bdbc4f44a).

- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L26382)

  Создать узел документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, или если ::qname имеет префикс и ::namespace — NULL, или если ::qname — NULL и ::namespace — не NULL, или если ::qname имеет префикс "xml" и ::namespace не "http://www.w3.org/XML/1998/namespace", или если ::impl не поддерживает функцию "XML" и ::namespace не NULL,
  DOM_WRONG_DOCUMENT_ERR    if ::doctype уже используется в документе или если он не был создан ::impl, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает эту функцию "XML" и язык, представленный через Document, не поддерживают namespace XML.

  На документ будет сделана ссылка, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на документ после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L26382):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [implementation.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L123) · [implementation.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f40c68b8b1831ab1).

- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L24628)

  Создайте узел type документа

  **Результат:** DOM_NO_ERR в случае успеха, DOM_INVALID_CHARACTER_ERR, если ::qname недействителен, DOM_NAMESPACE_ERR, если ::qname имеет неправильный формат, DOM_NOT_SUPPORTED_ERR, если ::impl не поддерживает функцию "XML", а язык, предоставляемый через Document, не поддерживает namespace XML.

  Будет ссылка на тип документа, поэтому клиенту не нужно делать это явно. Клиент должен отменить ссылку на тип документа после завершения работы с ним.

  **Форма вызова [`dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L24628):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [implementation.c:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L41) · [implementation.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4488c29556c01d7a).

- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L24681)

  Получить специализированный object, реализующий указанную функцию и версию.

  **Результат:** DOM_NO_ERR.

  Любая memory, выделенная этим вызовом, должна быть выделена с использованием предоставленной function (де)распределения memory.

  **Форма вызова [`dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L24681):**

  ```lm2
  document\dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [implementation.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L274) · [implementation.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a9a5c73b94d1466f).

- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L24664)

  Проверьте, реализует ли реализация DOM определенную функцию и версию.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L24664):**

  ```lm2
  document\dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [implementation.c:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L21) · [implementation.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57c64d260f55ed06).

- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L25973)

  **Форма вызова [`dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L25973):**

  ```lm2
  document\dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56d8e780256e6cb9).

- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L25880)

  **Форма вызова [`dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L25880):**

  ```lm2
  document\dom\libdom\dom_node_get_owner_document(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:319](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b110d6b32efc671e).

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
