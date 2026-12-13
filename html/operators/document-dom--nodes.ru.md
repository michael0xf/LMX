# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26587) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-nodes"></a>
## Узлы и элементы

Узел связывает родителя, детей и соседей. Вставка и удаление меняют дерево; операции character data изменяют текст, а атрибуты и пространства имён принадлежат элементам.

### Связи и операции над узлами

| Аргументы | Назначение и использование |
| --- | --- |
| `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `prefix`, `value`, `data`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `list`, `length` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |
| `node`, `new_child`, `old_child`, `other`, `ref_child`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L36329)

  **Форма вызова [`dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L36329):**

  ```lm2
  document\dom\libdom\dom_node_append_child(input_node input_new_child input_result)
  ```

  **Реализация в заголовке:** [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:36317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36317)

  Источник: [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:36317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36317) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36317)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_571e8ede95aa0197).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:368 (libdom: dom_node_append_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:36317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36317)

- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L35969)

  **Форма вызова [`dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L35969):**

  ```lm2
  document\dom\libdom\dom_node_clone_node(input_node input_deep input_result)
  ```

  **Реализация в заголовке:** [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:35958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35958)

  Источник: [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:35958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35958) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:35958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35958)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b36efe0bf5e2dcb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:389 (libdom: dom_node_clone_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:35958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35958)

- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L36274)

  **Форма вызова [`dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L36274):**

  ```lm2
  document\dom\libdom\dom_node_get_attributes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:36266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36266)

  Источник: [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:36266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36266) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36266)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d040cdf9138fd55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:310 (libdom: dom_node_get_attributes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:36266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36266)

- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L36204)

  **Форма вызова [`dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L36204):**

  ```lm2
  document\dom\libdom\dom_node_get_base(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57e039b328d099c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:458 (libdom: dom_node_get_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36287)

  **Форма вызова [`dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36287):**

  ```lm2
  document\dom\libdom\dom_node_get_child_nodes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:36279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36279)

  Источник: [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:36279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36279) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_080387c3722b13e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:260 (libdom: dom_node_get_child_nodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:36279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36279)

- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36077)

  **Форма вызова [`dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36077):**

  ```lm2
  document\dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
  ```

  **Реализация в заголовке:** [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:36063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36063)

  Источник: [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:36063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36063) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa8f78be67036c4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:548 (libdom: dom_node_get_feature)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:36063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36063)

- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L36159)

  **Форма вызова [`dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L36159):**

  ```lm2
  document\dom\libdom\dom_node_get_first_child(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  Источник: [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cb5052cd6af8d82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:269 (libdom: dom_node_get_first_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L36167)

  **Форма вызова [`dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L36167):**

  ```lm2
  document\dom\libdom\dom_node_get_last_child(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  Источник: [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ab493a2295c1daad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:279 (libdom: dom_node_get_last_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L36211)

  **Форма вызова [`dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L36211):**

  ```lm2
  document\dom\libdom\dom_node_get_local_name(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b6d881c26fa5589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:441 (libdom: dom_node_get_local_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L36218)

  **Форма вызова [`dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L36218):**

  ```lm2
  document\dom\libdom\dom_node_get_namespace(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e71047728b35284c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:417 (libdom: dom_node_get_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L36175)

  **Форма вызова [`dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L36175):**

  ```lm2
  document\dom\libdom\dom_node_get_next_sibling(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  Источник: [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_093a9868c9a72bb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:300 (libdom: dom_node_get_next_sibling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L36226)

  Все остальное виртуально.

  **Форма вызова [`dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L36226):**

  ```lm2
  document\dom\libdom\dom_node_get_node_name(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_210eafb45f91a1c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:215 (libdom: dom_node_get_node_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L35982)

  **Форма вызова [`dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L35982):**

  ```lm2
  document\dom\libdom\dom_node_get_node_type(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:35974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35974)

  Источник: [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:35974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35974) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:35974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35974)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73715297532b9ccf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:241 (libdom: dom_node_get_node_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:35974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35974)

- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L36233)

  **Форма вызова [`dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L36233):**

  ```lm2
  document\dom\libdom\dom_node_get_node_value(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa3cabe12f7f5788).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:223 (libdom: dom_node_get_node_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L36183)

  **Форма вызова [`dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L36183):**

  ```lm2
  document\dom\libdom\dom_node_get_parent_node(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  Источник: [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a25f8615153a5fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:250 (libdom: dom_node_get_parent_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L36240)

  **Форма вызова [`dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L36240):**

  ```lm2
  document\dom\libdom\dom_node_get_prefix(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1ee5cc551640cbcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:425 (libdom: dom_node_get_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L36191)

  **Форма вызова [`dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L36191):**

  ```lm2
  document\dom\libdom\dom_node_get_previous_sibling(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  Источник: [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8d9980dde4276ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:289 (libdom: dom_node_get_previous_sibling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:36150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36150)

- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L36247)

  **Форма вызова [`dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L36247):**

  ```lm2
  document\dom\libdom\dom_node_get_text_content(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  Источник: [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8c3e80beea1d95b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:479 (libdom: dom_node_get_text_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:36196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36196)

- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L27633)

  **Форма вызова [`dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L27633):**

  ```lm2
  document\dom\libdom\dom_node_get_user_data(input_node input_key input_result)
  ```

  **Реализация в заголовке:** [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:27622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27622)

  Источник: [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:27622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27622) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0693377e376b43fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:570 (libdom: dom_node_get_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:27622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27622)

- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L36138)

  **Форма вызова [`dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L36138):**

  ```lm2
  document\dom\libdom\dom_node_has_attributes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

  Источник: [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c606949e6cd29336).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:449 (libdom: dom_node_has_attributes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36145)

  **Форма вызова [`dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36145):**

  ```lm2
  document\dom\libdom\dom_node_has_child_nodes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

  Источник: [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08e217eec0ca2921).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:380 (libdom: dom_node_has_child_nodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:36130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36130)

- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L36384)

  **Форма вызова [`dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L36384):**

  ```lm2
  document\dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
  ```

  **Реализация в заголовке:** [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:36369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36369)

  Источник: [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:36369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36369) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36369)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38b714e2c2f613c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:328 (libdom: dom_node_insert_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:36369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36369)

- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L36093)

  **Форма вызова [`dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L36093):**

  ```lm2
  document\dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
  ```

  **Реализация в заголовке:** [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:36082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36082)

  Источник: [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:36082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36082) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6256046e78004e45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:517 (libdom: dom_node_is_default_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:36082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36082)

- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L36303)

  **Форма вызова [`dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L36303):**

  ```lm2
  document\dom\libdom\dom_node_is_equal(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

  Источник: [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d2b6275dd0e2497).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:537 (libdom: dom_node_is_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L36312)

  **Форма вызова [`dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L36312):**

  ```lm2
  document\dom\libdom\dom_node_is_same(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-497) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

  Источник: [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-497) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b39dfce6d99f001d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:497 (libdom: dom_node_is_same)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-497) · [Адаптер LMX: document.lm2:36292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36292)

- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L36058)

  **Форма вызова [`dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L36058):**

  ```lm2
  document\dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
  ```

  **Реализация в заголовке:** [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:36044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36044)

  Источник: [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:36044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36044) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2c168c97ae03f719).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:406 (libdom: dom_node_is_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:36044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36044)

- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L36125)

  **Форма вызова [`dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L36125):**

  ```lm2
  document\dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
  ```

  **Реализация в заголовке:** [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:36114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36114)

  Источник: [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:36114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36114) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36114)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a94184cedc083eb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:528 (libdom: dom_node_lookup_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:36114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36114)

- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L36110)

  **Форма вызова [`dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L36110):**

  ```lm2
  document\dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
  ```

  **Реализация в заголовке:** [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:36098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36098)

  Источник: [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:36098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36098) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b974f96c24c5b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:508 (libdom: dom_node_lookup_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:36098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36098)

- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L37002)

  **Форма вызова [`dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L37002):**

  ```lm2
  document\dom\libdom\dom_node_normalize(input_node)
  ```

  **Реализация в заголовке:** [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:36996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36996)

  Источник: [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:36996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36996) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36996)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2fbd6617412bfa2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:399 (libdom: dom_node_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:36996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36996)

- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L36862)

  method ref/unref определяют

  **Форма вызова [`dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L36862):**

  ```lm2
  document\dom\libdom\dom_node_ref(input_node)
  ```

  **Реализация в заголовке:** [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:36855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36855)

  Источник: [node.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:36855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36855) · [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:36855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36855)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_823b3836420dc3d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:178 (libdom: dom_node_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:36855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36855)

- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L36345)

  **Форма вызова [`dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L36345):**

  ```lm2
  document\dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
  ```

  **Реализация в заголовке:** [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:36333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36333)

  Источник: [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:36333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36333) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36333)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e327571e16c6d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:356 (libdom: dom_node_remove_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:36333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36333)

- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L36365)

  **Форма вызова [`dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L36365):**

  ```lm2
  document\dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
  ```

  **Реализация в заголовке:** [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36350)

  Источник: [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36350) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36350)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e02c5e957c94f6c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:342 (libdom: dom_node_replace_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36350)

- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L36019)

  **Форма вызова [`dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L36019):**

  ```lm2
  document\dom\libdom\dom_node_set_node_value(input_node input_value)
  ```

  **Реализация в заголовке:** [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011)

  Источник: [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88cb3652d4196b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:232 (libdom: dom_node_set_node_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011)

- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L36007)

  **Форма вызова [`dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L36007):**

  ```lm2
  document\dom\libdom\dom_node_set_prefix(input_node input_prefix)
  ```

  **Реализация в заголовке:** [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  Источник: [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fdd8d890e9ca551b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:433 (libdom: dom_node_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:35999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35999)

- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35995)

  **Форма вызова [`dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35995):**

  ```lm2
  document\dom\libdom\dom_node_set_text_content(input_node input_content)
  ```

  **Реализация в заголовке:** [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:35987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35987)

  Источник: [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:35987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35987) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:35987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55e6c234f11bfffb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:488 (libdom: dom_node_set_text_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:35987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35987)

- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L36039)

  **Форма вызова [`dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L36039):**

  ```lm2
  document\dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
  ```

  **Реализация в заголовке:** [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:36024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36024)

  Источник: [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:36024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36024) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97fea49bd15a7131).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:558 (libdom: dom_node_set_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:36024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36024)

- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L36872)

  **Форма вызова [`dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L36872):**

  ```lm2
  document\dom\libdom\dom_node_try_destroy(input_node)
  ```

  **Реализация в заголовке:** [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:36866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36866)

  Источник: [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:36866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36866) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36866)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ade14346b2c68f1a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:188 (libdom: dom_node_try_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:36866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36866)

- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L36881)

  **Форма вызова [`dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L36881):**

  ```lm2
  document\dom\libdom\dom_node_unref(input_node)
  ```

  **Реализация в заголовке:** [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

  Источник: [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38cef618b3afd847).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: node.h:195 (libdom: dom_node_unref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:36876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36876)

- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36413)

  **Форма вызова [`dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36413):**

  ```lm2
  document\dom\libdom\dom_nodelist_get_length(input_list input_length)
  ```

  <a id="worked-capi_b5511ea8dacd187f"></a>
  **Пример на LMX · `dom_nodelist_get_length`**

  Вызовем `dom_nodelist_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_nodelist_get_length(list length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nodelist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-199)

  Источник: [nodelist.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:36406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36406)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b5511ea8dacd187f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L37011)

  **Форма вызова [`dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L37011):**

  ```lm2
  document\dom\libdom\dom_nodelist_ref(input_list)
  ```

  **Реализация C:** [nodelist.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-138)

  Источник: [nodelist.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:37007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37007)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4acd69265d3223a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L37016)

  **Форма вызова [`dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L37016):**

  ```lm2
  document\dom\libdom\dom_nodelist_unref(input_list)
  ```

  **Реализация C:** [nodelist.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-152)

  Источник: [nodelist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:37007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37007)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa536c721f5306ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L34805)

  **Форма вызова [`dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L34805):**

  ```lm2
  document\dom\libdom\dom_attr_get_owner_element(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:34796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34796)

  Источник: [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:34796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34796) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:34796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34796)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c3e374991e68880).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L35617)

  **Форма вызова [`dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L35617):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute(input_element input_name input_value)
  ```

  **Реализация в заголовке:** [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:35606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35606)

  Источник: [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:35606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35606) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35606)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63b27f49a256f409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35632)

  **Форма вызова [`dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35632):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:35622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35622)

  Источник: [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:35622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35622) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35622)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_506af204a507df65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35567)

  **Форма вызова [`dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35567):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:35553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35553)

  Источник: [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:35553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35553) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a779cd9203e83f6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35548)

  **Форма вызова [`dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35548):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
  ```

  **Реализация в заголовке:** [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:35533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35533)

  Источник: [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:35533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35533) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35533)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb9371a2e72ae775).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L35690)

  **Форма вызова [`dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L35690):**

  ```lm2
  document\dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
  ```

  **Реализация в заголовке:** [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:35680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35680)

  Источник: [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:35680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35680) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35680)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97674c07cd1f7721).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35647)

  **Форма вызова [`dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35647):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:35637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35637)

  Источник: [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:35637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35637) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35637)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7d4e7f1bedd051d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35586)

  **Форма вызова [`dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35586):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:35572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35572)

  Источник: [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:35572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35572) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35572)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_178471c2c100863d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L35703)

  **Форма вызова [`dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L35703):**

  ```lm2
  document\dom\libdom\dom_element_get_schema_type_info(input_element input_result)
  ```

  **Реализация в заголовке:** [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:35695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35695)

  Источник: [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:35695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35695) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35695)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55fff20364cef41d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35675)

  **Форма вызова [`dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35675):**

  ```lm2
  document\dom\libdom\dom_element_get_tag_name(input_element input_name)
  ```

  **Реализация в заголовке:** [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35667)

  Источник: [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35667) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f891be09c8fdb3a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L35601)

  **Форма вызова [`dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L35601):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:35591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35591)

  Источник: [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:35591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35591) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35591)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1e133bc47d52fd59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35528)

  **Форма вызова [`dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35528):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:35514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35514)

  Источник: [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:35514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35514) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35514)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a1592bf093689cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L35662)

  **Форма вызова [`dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L35662):**

  ```lm2
  document\dom\libdom\dom_element_has_class(input_element input_name input_match)
  ```

  **Реализация в заголовке:** [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:35652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35652)

  Источник: [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:35652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35652) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35652)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6bc549fae862c4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L27764)

  function для реализации некоторых callback выбора libcss. Обратите внимание, что они не принимают ссылку на возвращаемый элемент, поэтому они называются UNSAFE, если вам требуется, чтобы возвращаемый элемент продолжал существовать после следующего раза, когда DOM получит возможность измениться.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L27764):**

  ```lm2
  document\dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить именованный родительский узел

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1242)

  Источник: [element.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1232) · [element.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:27751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27751)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fab0ecfb28b3dca3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L27779)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L27779):**

  ```lm2
  document\dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1274)

  Источник: [element.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1264) · [element.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:27768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27768)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_777111b93bb54270).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L27793)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L27793):**

  ```lm2
  document\dom\libdom\dom_element_parent_node(input_element input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1306)

  Источник: [element.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1296) · [element.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-357) · [Адаптер LMX: document.lm2:27784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27784)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33c5b23bb0129325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L35426)

  **Форма вызова [`dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L35426):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute(input_element input_name)
  ```

  **Реализация в заголовке:** [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:35418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35418)

  Источник: [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:35418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35418) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35418)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ad16409dcfd34ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35735)

  **Форма вызова [`dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35735):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  Источник: [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_77a855e42aa6513a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35472)

  **Форма вызова [`dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35472):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
  ```

  **Реализация в заголовке:** [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:35460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35460)

  Источник: [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:35460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35460) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35460)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4610e6cd31d21006).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L35456)

  **Форма вызова [`dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L35456):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute(input_element input_name input_value)
  ```

  **Реализация в заголовке:** [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:35446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35446)

  Источник: [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:35446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35446) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35446)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d065530cba1f768).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35745)

  **Форма вызова [`dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35745):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  Источник: [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4802ee0d0c1a0a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35755)

  **Форма вызова [`dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35755):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  Источник: [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35724)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d754cc492c3e88c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35509)

  **Форма вызова [`dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35509):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
  ```

  **Реализация в заголовке:** [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:35496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35496)

  Источник: [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:35496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35496) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35496)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1b23f59e8844280).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L35441)

  **Форма вызова [`dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L35441):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
  ```

  **Реализация в заголовке:** [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:35431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35431)

  Источник: [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:35431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35431) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35431)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85765c2336835ef0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35719)

  **Форма вызова [`dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35719):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
  ```

  **Реализация в заголовке:** [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:35708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35708)

  Источник: [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:35708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35708) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35708)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be09fde8d9fc661d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35491)

  **Форма вызова [`dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35491):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
  ```

  **Реализация в заголовке:** [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:35477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35477)

  Источник: [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:35477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35477) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:35477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35477)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31ec81eed244b2f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L35953)

  **Форма вызова [`dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L35953):**

  ```lm2
  document\dom\libdom\dom_namednodemap_get_length(input_map input_length)
  ```

  <a id="worked-capi_a47c62e8957481e9"></a>
  **Пример на LMX · `dom_namednodemap_get_length`**

  Вызовем `dom_namednodemap_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_namednodemap_get_length(map length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [namednodemap.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-119)

  Источник: [namednodemap.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:35946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35946)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a47c62e8957481e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L36986)

  **Форма вызова [`dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L36986):**

  ```lm2
  document\dom\libdom\dom_namednodemap_ref(input_map)
  ```

  **Реализация C:** [namednodemap.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-84)

  Источник: [namednodemap.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:36982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36982)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67b8bb3e99d85297).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L36991)

  **Форма вызова [`dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L36991):**

  ```lm2
  document\dom\libdom\dom_namednodemap_unref(input_map)
  ```

  **Реализация C:** [namednodemap.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-98)

  Источник: [namednodemap.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:36982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36982)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7ff4f9866357609).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L34831)

  **Форма вызова [`dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L34831):**

  ```lm2
  document\dom\libdom\dom_characterdata_append_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34823)

  Источник: [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34823) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d6d073720039507).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L34895)

  **Форма вызова [`dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L34895):**

  ```lm2
  document\dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
  ```

  **Реализация в заголовке:** [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:34884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34884)

  Источник: [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:34884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34884)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94f5e5c5ccb9a247).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L34864)

  **Форма вызова [`dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L34864):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:34856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34856)

  Источник: [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:34856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34856)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0af4432eb7753e86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L34851)

  **Форма вызова [`dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L34851):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_length(input_cdata input_length)
  ```

  <a id="worked-capi_1194f2b573e84593"></a>
  **Пример на LMX · `dom_characterdata_get_length`**

  Вызовем `dom_characterdata_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_characterdata_get_length(cdata length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:34843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34843)

  Источник: [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:34843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34843)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1194f2b573e84593).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L34879)

  **Форма вызова [`dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L34879):**

  ```lm2
  document\dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:34869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34869)

  Источник: [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:34869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34869) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d64ac7982c61ce89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L34913)

  **Форма вызова [`dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L34913):**

  ```lm2
  document\dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:34900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34900)

  Источник: [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:34900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34900) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f46d35ec78ba941).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L34838)

  **Форма вызова [`dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L34838):**

  ```lm2
  document\dom\libdom\dom_characterdata_set_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34823)

  Источник: [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34823)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e0c709e54be2d98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L34931)

  **Форма вызова [`dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L34931):**

  ```lm2
  document\dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:34918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34918)

  Источник: [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:34918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34918) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5678a36a5da6eeb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L36442)

  **Форма вызова [`dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L36442):**

  ```lm2
  document\dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
  ```

  **Реализация в заголовке:** [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:36434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36434)

  Источник: [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:36434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36434)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3f378121215aeb05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L36455)

  **Форма вызова [`dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L36455):**

  ```lm2
  document\dom\libdom\dom_text_get_whole_text(input_text input_result)
  ```

  **Реализация в заголовке:** [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:36447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36447)

  Источник: [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:36447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36447)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c86af1b45672283).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L36429)

  **Форма вызова [`dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L36429):**

  ```lm2
  document\dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
  ```

  **Реализация в заголовке:** [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:36418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36418)

  Источник: [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:36418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36418) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8d42cd875f5abd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L36470)

  **Форма вызова [`dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L36470):**

  ```lm2
  document\dom\libdom\dom_text_split_text(input_text input_offset input_result)
  ```

  **Реализация в заголовке:** [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:36460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36460)

  Источник: [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:36460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36460)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d04e245d860c7aed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28665)

  **Форма вызова [`dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28665):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
  ```

  **Реализация через макрос:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-210) · [тело макроса: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-174)

  Источник: [html_basefont_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:28657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28657)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0edc7dc2d3bcf1a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28677)

  **Форма вызова [`dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28677):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
  ```

  **Реализация через макрос:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-211) · [тело макроса: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-174)

  Источник: [html_basefont_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:28669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28669)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_07d69b9359414724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28652)

  Получить свойство ширины

  **Форма вызова [`dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28652):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
  ```

  **Реализация C:** [html_basefont_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-92)

  Источник: [html_basefont_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-87) · [html_basefont_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:28644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28644)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4bb710229128f42f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28627)

  **Форма вызова [`dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28627):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
  ```

  **Реализация через макрос:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-210) · [тело макроса: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-191)

  Источник: [html_basefont_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:28619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28619)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0a9aa90cf2bd5587).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28639)

  **Форма вызова [`dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28639):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
  ```

  **Реализация через макрос:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-211) · [тело макроса: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-191)

  Источник: [html_basefont_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:28631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28631)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_74f486afd300f24d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28690)

  Установите свойство ширины

  **Форма вызова [`dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28690):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
  ```

  <a id="worked-capi_4f78f3014bcacf6b"></a>
  **Пример на LMX · `dom_html_base_font_element_set_size`**

  Вызовем `dom_html_base_font_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_base_font_element_set_size(element size)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_basefont_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-104)

  Источник: [html_basefont_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-99) · [html_basefont_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:28682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28682)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f78f3014bcacf6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L28848)

  **Форма вызова [`dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L28848):**

  ```lm2
  document\dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
  ```

  **Реализация через макрос:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-188) · [тело макроса: html_br_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-151)

  Источник: [html_br_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:28841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28841)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52f2fff9419da087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L28836)

  **Форма вызова [`dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L28836):**

  ```lm2
  document\dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
  ```

  **Реализация через макрос:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-188) · [тело макроса: html_br_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-168)

  Источник: [html_br_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:28829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28829)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a59a8367e7a42c29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29026)

  **Форма вызова [`dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29026):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
  ```

  **Реализация C:** [html_canvas_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-184)

  Источник: [html_canvas_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:29019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29019)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7506bc762961fdf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29038)

  API function

  **Форма вызова [`dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29038):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
  ```

  **Реализация C:** [html_canvas_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-152)

  Источник: [html_canvas_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-148) · [html_canvas_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29030)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3bdd9f33eab8b617).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29003)

  **Форма вызова [`dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29003):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
  ```

  **Реализация C:** [html_canvas_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-206)

  Источник: [html_canvas_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:28996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28996)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43cb1eeaa0103340).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29014)

  **Форма вызова [`dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29014):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
  ```

  **Реализация C:** [html_canvas_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-174)

  Источник: [html_canvas_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:29007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29007)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1262434212fc57ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29112)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29112):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_directory_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-94)

  Источник: [html_directory_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-87) · [html_directory_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29103)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30bb81c92eebf48d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29098)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29098):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_directory_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-108)

  Источник: [html_directory_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-101) · [html_directory_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29089)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0541ef510d5f5a79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29136)

  **Форма вызова [`dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29136):**

  ```lm2
  document\dom\libdom\dom_html_div_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-187) · [тело макроса: html_div_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-150)

  Источник: [html_div_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1034ffc9327b81f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29124)

  **Форма вызова [`dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29124):**

  ```lm2
  document\dom\libdom\dom_html_div_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-187) · [тело макроса: html_div_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-167)

  Источник: [html_div_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29117)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b573cc7c1b2bf65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29164)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29164):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_dlist_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-94)

  Источник: [html_dlist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-87) · [html_dlist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7734260b7dfbc7c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29150)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29150):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_dlist_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-108)

  Источник: [html_dlist_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-101) · [html_dlist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0571ac96515a62ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L29394)

  **Форма вызова [`dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L29394):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_color(input_ele input_color)
  ```

  **Реализация через макрос:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-188) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29387)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ccd0616aff9f3258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L29405)

  **Форма вызова [`dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L29405):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_face(input_ele input_face)
  ```

  **Реализация через макрос:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-189) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29398)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d14c0149a7e3d9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29416)

  **Форма вызова [`dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29416):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-190) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:29409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29409)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c6615621f33c405b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L29360)

  **Форма вызова [`dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L29360):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_color(input_ele input_color)
  ```

  **Реализация через макрос:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-188) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29353)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e47ac0d09da1a4d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L29371)

  **Форма вызова [`dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L29371):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_face(input_ele input_face)
  ```

  **Реализация через макрос:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-189) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:29364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29364)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8f7589cf5ffd6df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29382)

  **Форма вызова [`dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29382):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-190) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:29375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29375)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d3a50cd451e126ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29827)

  **Форма вызова [`dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29827):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-187) · [тело макроса: html_heading_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-150)

  Источник: [html_heading_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29820)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d1656782be4e8c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29815)

  **Форма вызова [`dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29815):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-187) · [тело макроса: html_heading_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-167)

  Источник: [html_heading_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29808)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a7a6024aa0629e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29912)

  **Форма вызова [`dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29912):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-216) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:29905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29905)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1abaed40a53ea318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L29889)

  Получите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L29889):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
  ```

  **Реализация C:** [html_hr_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-94)

  Источник: [html_hr_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-87) · [html_hr_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29880)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2bff823caddce32d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29923)

  **Форма вызова [`dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29923):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_size(input_element input_size)
  ```

  **Реализация через макрос:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-215) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:29916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29916)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ec9ee0c6585beed3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29901)

  **Форма вызова [`dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29901):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
  ```

  **Реализация через макрос:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-217) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29894)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12ea7eb98d1cfbc2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29875)

  **Форма вызова [`dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29875):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-216) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:29868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29868)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f954e5e74ae7a70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L29841)

  Установите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L29841):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
  ```

  **Реализация C:** [html_hr_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-108)

  Источник: [html_hr_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-101) · [html_hr_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29832)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9827d1b750fce76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29853)

  **Форма вызова [`dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29853):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-215) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:29846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29846)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b2d5728f392a516).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29864)

  **Форма вызова [`dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29864):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
  ```

  **Реализация через макрос:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-217) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:29857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29857)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a84edb39711baccc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L30860)

  **Форма вызова [`dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L30860):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
  ```

  **Реализация через макрос:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-184) · [тело макроса: html_isindex_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-148)

  Источник: [html_isindex_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:30853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30853)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9293c2578e0adf88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L30848)

  **Форма вызова [`dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L30848):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
  ```

  **Реализация через макрос:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-184) · [тело макроса: html_isindex_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-165)

  Источник: [html_isindex_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:30841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30841)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f515a745ad74de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30983)

  **Форма вызова [`dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30983):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
  ```

  **Реализация через макрос:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-222) · [тело макроса: html_legend_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-185)

  Источник: [html_legend_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:30976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30976)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b409000bba9f9df5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30994)

  **Форма вызова [`dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30994):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_align(input_element input_align)
  ```

  **Реализация C:** [html_legend_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-225)

  Источник: [html_legend_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e46ffbce9863e02a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30957)

  **Форма вызова [`dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30957):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
  ```

  **Реализация через макрос:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-222) · [тело макроса: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-202)

  Источник: [html_legend_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:30950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70b2d557b411a381).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30946)

  **Форма вызова [`dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30946):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
  ```

  **Реализация через макрос:** [html_legend_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-223) · [тело макроса: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-202)

  Источник: [html_legend_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:30939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30939)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d3b3942eee1b96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31044)

  **Форма вызова [`dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31044):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-211) · [тело макроса: html_li_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-174)

  Источник: [html_li_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:31037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31037)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb6078bd07e44dbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31020)

  Получить значение свойства

  **Форма вызова [`dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31020):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_value(input_ele input_value)
  ```

  **Реализация C:** [html_li_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-92)

  Источник: [html_li_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-87) · [html_li_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:31012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31012)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0521480ab0582fd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31032)

  **Форма вызова [`dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31032):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-211) · [тело макроса: html_li_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-191)

  Источник: [html_li_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:31025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31025)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cab307926b1f108).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31007)

  Установите значение свойства

  **Форма вызова [`dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31007):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_value(input_ele input_value)
  ```

  **Реализация C:** [html_li_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-104)

  Источник: [html_li_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-99) · [html_li_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c1556691d23648a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31316)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31316):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_menu_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-94)

  Источник: [html_menu_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-87) · [html_menu_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:31307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31307)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31025f73f526ada3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31302)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31302):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_menu_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-108)

  Источник: [html_menu_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-101) · [html_menu_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:31293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31293)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b3e802bbe7b39a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31441)

  **Форма вызова [`dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31441):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
  ```

  **Реализация через макрос:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-188) · [тело макроса: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-151)

  Источник: [html_mod_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31434)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83bb31acadd4ec2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L31452)

  **Форма вызова [`dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L31452):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
  ```

  **Реализация через макрос:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-189) · [тело макроса: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-151)

  Источник: [html_mod_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:31445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31445)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e19d3891d29e9588).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31418)

  **Форма вызова [`dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31418):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
  ```

  **Реализация через макрос:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-188) · [тело макроса: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-168)

  Источник: [html_mod_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:31411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31411)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b25532eca33301d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L31429)

  **Форма вызова [`dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L31429):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
  ```

  **Реализация через макрос:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-189) · [тело макроса: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-168)

  Источник: [html_mod_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:31422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c34e5c5b5f949d95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31921)

  Получите компактное свойство

  **Форма вызова [`dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31921):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_olist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-92)

  Источник: [html_olist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-87) · [html_olist_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:31913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31913)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_627845216757a3d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L31896)

  Начало Недвижимость

  **Форма вызова [`dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L31896):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
  ```

  **Реализация C:** [html_olist_element.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-116)

  Источник: [html_olist_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-111) · [html_olist_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31888)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a36ed829811be4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31933)

  **Форма вызова [`dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31933):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-235) · [тело макроса: html_olist_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-198)

  Источник: [html_olist_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:31926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31926)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_84c97fa240693846).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31883)

  Установите компактное свойство

  **Форма вызова [`dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31883):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_olist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-104)

  Источник: [html_olist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-99) · [html_olist_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:31875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31875)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8608881e7ec0779b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L31870)

  Установите начальное свойство

  **Форма вызова [`dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L31870):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
  ```

  **Реализация C:** [html_olist_element.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-128)

  Источник: [html_olist_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-123) · [html_olist_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:31862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31862)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8edcbe65c25e0f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31908)

  **Форма вызова [`dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31908):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-235) · [тело макроса: html_olist_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-215)

  Источник: [html_olist_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:31901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31901)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56028b3332958680).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31973)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31973):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
  ```

  **Реализация C:** [html_opt_group_element.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-97)

  Источник: [html_opt_group_element.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-90) · [html_opt_group_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:31964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31964)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2809e42120f79bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31985)

  **Форма вызова [`dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31985):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
  ```

  **Реализация через макрос:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-218) · [тело макроса: html_opt_group_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-181)

  Источник: [html_opt_group_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:31978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31978)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d80d1b6826934ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31947)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31947):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
  ```

  **Реализация C:** [html_opt_group_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-111)

  Источник: [html_opt_group_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-104) · [html_opt_group_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31938)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_711d37fbaef524e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31959)

  **Форма вызова [`dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31959):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
  ```

  **Реализация через макрос:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-218) · [тело макроса: html_opt_group_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-198)

  Источник: [html_opt_group_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:31952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0900db0ebfb5e66d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32243)

  **Форма вызова [`dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32243):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-187) · [тело макроса: html_paragraph_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-150)

  Источник: [html_paragraph_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:32236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32236)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d331d9a9e74d1387).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32231)

  **Форма вызова [`dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32231):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-187) · [тело макроса: html_paragraph_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-167)

  Источник: [html_paragraph_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32224)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24853993c2922203).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32359)

  Получить свойство ширины

  **Форма вызова [`dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32359):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_get_width(input_element input_width)
  ```

  **Реализация C:** [html_pre_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-92)

  Источник: [html_pre_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-87) · [html_pre_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:32351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32351)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_59e9bc499e30e9f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32346)

  Установите свойство ширины

  **Форма вызова [`dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32346):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_set_width(input_element input_width)
  ```

  **Реализация C:** [html_pre_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-104)

  Источник: [html_pre_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-99) · [html_pre_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:32338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32338)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e8e71714324d2a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L32383)

  **Форма вызова [`dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L32383):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
  ```

  **Реализация через макрос:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-187) · [тело макроса: html_quote_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-150)

  Источник: [html_quote_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:32376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32376)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf03b70c1c4007fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L32371)

  **Форма вызова [`dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L32371):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
  ```

  **Реализация через макрос:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-187) · [тело макроса: html_quote_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-167)

  Источник: [html_quote_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32364)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e34944334faae38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34457)

  Получите компактное свойство

  **Форма вызова [`dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34457):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_ulist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-92)

  Источник: [html_ulist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-87) · [html_ulist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:34449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34449)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a21269799c0bc0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34469)

  **Форма вызова [`dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34469):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-211) · [тело макроса: html_ulist_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-174)

  Источник: [html_ulist_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:34462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34462)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b4dad24fbf5bdd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L34432)

  Установите компактное свойство

  **Форма вызова [`dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L34432):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_ulist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-104)

  Источник: [html_ulist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-99) · [html_ulist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:34424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34424)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_421dbc6c33a34347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L34444)

  **Форма вызова [`dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L34444):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-211) · [тело макроса: html_ulist_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-191)

  Источник: [html_ulist_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:34437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34437)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_99a536cc6e6a2cc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L27566)

  Пройдите по поддереву DOM.

  **Результат:** false для досрочного прекращения ходьбы, в противном случае — true.

  **Форма вызова [`libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L27566):**

  ```lm2
  document\dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс описан в include/dom/walk.h

  </details>

  **Реализация C:** [walk.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=ru#line-50)

  Источник: [walk.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=ru#line-49) · [walk.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fwalk.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:27553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40613bca4daeaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
