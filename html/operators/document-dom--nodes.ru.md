# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.dom`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document.dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L35341)

  **Форма вызова [`dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L35341):**

  ```lm2
  document.dom\libdom\dom_node_append_child(input_node input_new_child input_result)
  ```

  **Реализация в заголовке:** [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-368) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35330)

  Источник: [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-368) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35330) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35330)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_571e8ede95aa0197).

  <a id="reading-method-capi_571e8ede95aa0197"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L34985)

  **Форма вызова [`dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L34985):**

  ```lm2
  document.dom\libdom\dom_node_clone_node(input_node input_deep input_result)
  ```

  **Реализация в заголовке:** [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-389) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34974)

  Источник: [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-389) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34974) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34974)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b36efe0bf5e2dcb2).

  <a id="reading-method-capi_b36efe0bf5e2dcb2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L35288)

  **Форма вызова [`dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L35288):**

  ```lm2
  document.dom\libdom\dom_node_get_attributes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-310) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35280)

  Источник: [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-310) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35280) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35280)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d040cdf9138fd55).

  <a id="reading-method-capi_1d040cdf9138fd55"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L35218)

  **Форма вызова [`dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L35218):**

  ```lm2
  document.dom\libdom\dom_node_get_base(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-458) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-458) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57e039b328d099c5).

  <a id="reading-method-capi_57e039b328d099c5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35301)

  **Форма вызова [`dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35301):**

  ```lm2
  document.dom\libdom\dom_node_get_child_nodes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-260) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35293)

  Источник: [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-260) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35293) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35293)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_080387c3722b13e5).

  <a id="reading-method-capi_080387c3722b13e5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L35091)

  **Форма вызова [`dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L35091):**

  ```lm2
  document.dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
  ```

  **Реализация в заголовке:** [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-548) · [LMX adapter: document.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35078)

  Источник: [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-548) · [LMX adapter: document.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35078) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa8f78be67036c4d).

  <a id="reading-method-capi_fa8f78be67036c4d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L35173)

  **Форма вызова [`dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L35173):**

  ```lm2
  document.dom\libdom\dom_node_get_first_child(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-269) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  Источник: [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-269) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cb5052cd6af8d82).

  <a id="reading-method-capi_0cb5052cd6af8d82"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L35181)

  **Форма вызова [`dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L35181):**

  ```lm2
  document.dom\libdom\dom_node_get_last_child(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-279) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  Источник: [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-279) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ab493a2295c1daad).

  <a id="reading-method-capi_ab493a2295c1daad"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L35225)

  **Форма вызова [`dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L35225):**

  ```lm2
  document.dom\libdom\dom_node_get_local_name(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-441) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-441) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b6d881c26fa5589).

  <a id="reading-method-capi_1b6d881c26fa5589"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L35232)

  **Форма вызова [`dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L35232):**

  ```lm2
  document.dom\libdom\dom_node_get_namespace(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-417) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-417) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e71047728b35284c).

  <a id="reading-method-capi_e71047728b35284c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L35189)

  **Форма вызова [`dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L35189):**

  ```lm2
  document.dom\libdom\dom_node_get_next_sibling(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-300) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  Источник: [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-300) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_093a9868c9a72bb2).

  <a id="reading-method-capi_093a9868c9a72bb2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L35240)

  Все остальное виртуально.

  **Форма вызова [`dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L35240):**

  ```lm2
  document.dom\libdom\dom_node_get_node_name(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-215) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-213) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-215) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_210eafb45f91a1c5).

  <a id="reading-method-capi_210eafb45f91a1c5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L34998)

  **Форма вызова [`dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L34998):**

  ```lm2
  document.dom\libdom\dom_node_get_node_type(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-241) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34990)

  Источник: [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-241) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34990) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34990)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73715297532b9ccf).

  <a id="reading-method-capi_73715297532b9ccf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L35247)

  **Форма вызова [`dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L35247):**

  ```lm2
  document.dom\libdom\dom_node_get_node_value(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-223) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-223) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa3cabe12f7f5788).

  <a id="reading-method-capi_fa3cabe12f7f5788"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35197)

  **Форма вызова [`dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35197):**

  ```lm2
  document.dom\libdom\dom_node_get_parent_node(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-250) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  Источник: [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-250) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a25f8615153a5fe).

  <a id="reading-method-capi_5a25f8615153a5fe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L35254)

  **Форма вызова [`dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L35254):**

  ```lm2
  document.dom\libdom\dom_node_get_prefix(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-425) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-425) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1ee5cc551640cbcc).

  <a id="reading-method-capi_1ee5cc551640cbcc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L35205)

  **Форма вызова [`dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L35205):**

  ```lm2
  document.dom\libdom\dom_node_get_previous_sibling(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-289) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  Источник: [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-289) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8d9980dde4276ee).

  <a id="reading-method-capi_f8d9980dde4276ee"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L35261)

  **Форма вызова [`dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L35261):**

  ```lm2
  document.dom\libdom\dom_node_get_text_content(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-479) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  Источник: [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-479) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8c3e80beea1d95b).

  <a id="reading-method-capi_b8c3e80beea1d95b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L26673)

  **Форма вызова [`dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L26673):**

  ```lm2
  document.dom\libdom\dom_node_get_user_data(input_node input_key input_result)
  ```

  **Реализация в заголовке:** [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-570) · [LMX adapter: document.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26662)

  Источник: [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-570) · [LMX adapter: document.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26662) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0693377e376b43fe).

  <a id="reading-method-capi_0693377e376b43fe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L35152)

  **Форма вызова [`dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L35152):**

  ```lm2
  document.dom\libdom\dom_node_has_attributes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-449) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144)

  Источник: [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-449) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c606949e6cd29336).

  <a id="reading-method-capi_c606949e6cd29336"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35159)

  **Форма вызова [`dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35159):**

  ```lm2
  document.dom\libdom\dom_node_has_child_nodes(input_node input_result)
  ```

  **Реализация в заголовке:** [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-380) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144)

  Источник: [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-380) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08e217eec0ca2921).

  <a id="reading-method-capi_08e217eec0ca2921"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L35391)

  **Форма вызова [`dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L35391):**

  ```lm2
  document.dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
  ```

  **Реализация в заголовке:** [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-328) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35378)

  Источник: [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-328) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35378) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35378)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38b714e2c2f613c0).

  <a id="reading-method-capi_38b714e2c2f613c0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L35107)

  **Форма вызова [`dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L35107):**

  ```lm2
  document.dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
  ```

  **Реализация в заголовке:** [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-517) · [LMX adapter: document.lm2:35096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35096)

  Источник: [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-517) · [LMX adapter: document.lm2:35096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35096) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6256046e78004e45).

  <a id="reading-method-capi_6256046e78004e45"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L35316)

  **Форма вызова [`dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L35316):**

  ```lm2
  document.dom\libdom\dom_node_is_equal(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-537) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306)

  Источник: [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-537) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d2b6275dd0e2497).

  <a id="reading-method-capi_9d2b6275dd0e2497"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L35325)

  **Форма вызова [`dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L35325):**

  ```lm2
  document.dom\libdom\dom_node_is_same(input_node input_other input_result)
  ```

  **Реализация в заголовке:** [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-497) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306)

  Источник: [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-497) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b39dfce6d99f001d).

  <a id="reading-method-capi_b39dfce6d99f001d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L35073)

  **Форма вызова [`dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L35073):**

  ```lm2
  document.dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
  ```

  **Реализация в заголовке:** [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-406) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35060)

  Источник: [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-406) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35060) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2c168c97ae03f719).

  <a id="reading-method-capi_2c168c97ae03f719"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L35139)

  **Форма вызова [`dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L35139):**

  ```lm2
  document.dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
  ```

  **Реализация в заголовке:** [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-528) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35128)

  Источник: [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-528) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35128) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35128)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a94184cedc083eb4).

  <a id="reading-method-capi_a94184cedc083eb4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L35124)

  **Форма вызова [`dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L35124):**

  ```lm2
  document.dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
  ```

  **Реализация в заголовке:** [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-508) · [LMX adapter: document.lm2:35112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35112)

  Источник: [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-508) · [LMX adapter: document.lm2:35112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35112) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b974f96c24c5b2f).

  <a id="reading-method-capi_1b974f96c24c5b2f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L36006)

  **Форма вызова [`dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L36006):**

  ```lm2
  document.dom\libdom\dom_node_normalize(input_node)
  ```

  **Реализация в заголовке:** [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-399) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36000)

  Источник: [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-399) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36000) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36000)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2fbd6617412bfa2e).

  <a id="reading-method-capi_2fbd6617412bfa2e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L35866)

  method ref/unref определяют

  **Форма вызова [`dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L35866):**

  ```lm2
  document.dom\libdom\dom_node_ref(input_node)
  ```

  **Реализация в заголовке:** [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-178) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35859)

  Источник: [node.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-176) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35859) · [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-178) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35859)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_823b3836420dc3d7).

  <a id="reading-method-capi_823b3836420dc3d7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L35356)

  **Форма вызова [`dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L35356):**

  ```lm2
  document.dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
  ```

  **Реализация в заголовке:** [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-356) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35345)

  Источник: [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-356) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35345) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35345)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e327571e16c6d6).

  <a id="reading-method-capi_19e327571e16c6d6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L35374)

  **Форма вызова [`dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L35374):**

  ```lm2
  document.dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
  ```

  **Реализация в заголовке:** [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-342) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35361)

  Источник: [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-342) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35361) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35361)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e02c5e957c94f6c1).

  <a id="reading-method-capi_e02c5e957c94f6c1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L35035)

  **Форма вызова [`dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L35035):**

  ```lm2
  document.dom\libdom\dom_node_set_node_value(input_node input_value)
  ```

  **Реализация в заголовке:** [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-232) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35027)

  Источник: [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-232) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35027) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35027)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88cb3652d4196b50).

  <a id="reading-method-capi_88cb3652d4196b50"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L35023)

  **Форма вызова [`dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L35023):**

  ```lm2
  document.dom\libdom\dom_node_set_prefix(input_node input_prefix)
  ```

  **Реализация в заголовке:** [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-433) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35015)

  Источник: [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-433) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35015) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35015)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fdd8d890e9ca551b).

  <a id="reading-method-capi_fdd8d890e9ca551b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35011)

  **Форма вызова [`dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35011):**

  ```lm2
  document.dom\libdom\dom_node_set_text_content(input_node input_content)
  ```

  **Реализация в заголовке:** [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-488) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35003)

  Источник: [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-488) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35003) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55e6c234f11bfffb).

  <a id="reading-method-capi_55e6c234f11bfffb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L35055)

  **Форма вызова [`dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L35055):**

  ```lm2
  document.dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
  ```

  **Реализация в заголовке:** [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-558) · [LMX adapter: document.lm2:35040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35040)

  Источник: [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-558) · [LMX adapter: document.lm2:35040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35040) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97fea49bd15a7131).

  <a id="reading-method-capi_97fea49bd15a7131"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L35876)

  **Форма вызова [`dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L35876):**

  ```lm2
  document.dom\libdom\dom_node_try_destroy(input_node)
  ```

  **Реализация в заголовке:** [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-188) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35870)

  Источник: [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-188) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35870) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ade14346b2c68f1a).

  <a id="reading-method-capi_ade14346b2c68f1a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L35885)

  **Форма вызова [`dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L35885):**

  ```lm2
  document.dom\libdom\dom_node_unref(input_node)
  ```

  **Реализация в заголовке:** [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-195) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35880)

  Источник: [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=ru#line-195) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35880) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=ru#line-50) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35880)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38cef618b3afd847).

  <a id="reading-method-capi_38cef618b3afd847"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35419)

  **Форма вызова [`dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35419):**

  ```lm2
  document.dom\libdom\dom_nodelist_get_length(input_list input_length)
  ```

  <a id="worked-capi_b5511ea8dacd187f"></a>
  **Пример на LMX · `dom_nodelist_get_length`**

  Вызовем `dom_nodelist_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_nodelist_get_length(list length)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nodelist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-199)

  Источник: [nodelist.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-20) · [LMX adapter: document.lm2:35412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35412)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b5511ea8dacd187f).

  <a id="reading-method-capi_b5511ea8dacd187f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L36015)

  **Форма вызова [`dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L36015):**

  ```lm2
  document.dom\libdom\dom_nodelist_ref(input_list)
  ```

  **Реализация C:** [nodelist.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-138)

  Источник: [nodelist.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-17) · [LMX adapter: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4acd69265d3223a8).

  <a id="reading-method-capi_4acd69265d3223a8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L36020)

  **Форма вызова [`dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L36020):**

  ```lm2
  document.dom\libdom\dom_nodelist_unref(input_list)
  ```

  **Реализация C:** [nodelist.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=ru#line-152)

  Источник: [nodelist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=ru#line-18) · [LMX adapter: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa536c721f5306ff).

  <a id="reading-method-capi_aa536c721f5306ff"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document.dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L33838)

  **Форма вызова [`dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L33838):**

  ```lm2
  document.dom\libdom\dom_attr_get_owner_element(input_attr input_result)
  ```

  **Реализация в заголовке:** [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-86) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33829)

  Источник: [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=ru#line-86) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33829) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33829)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c3e374991e68880).

  <a id="reading-method-capi_0c3e374991e68880"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L34633)

  **Форма вызова [`dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L34633):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute(input_element input_name input_value)
  ```

  **Реализация в заголовке:** [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-110) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34622)

  Источник: [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-110) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34622) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34622)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63b27f49a256f409).

  <a id="reading-method-capi_63b27f49a256f409"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34648)

  **Форма вызова [`dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34648):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-139) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34638)

  Источник: [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-139) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34638) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34638)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_506af204a507df65).

  <a id="reading-method-capi_506af204a507df65"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34584)

  **Форма вызова [`dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34584):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-224) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34571)

  Источник: [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-224) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34571) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34571)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a779cd9203e83f6d).

  <a id="reading-method-capi_a779cd9203e83f6d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34566)

  **Форма вызова [`dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34566):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
  ```

  **Реализация в заголовке:** [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-186) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34552)

  Источник: [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-186) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34552) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34552)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb9371a2e72ae775).

  <a id="reading-method-capi_bb9371a2e72ae775"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L34706)

  **Форма вызова [`dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L34706):**

  ```lm2
  document.dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
  ```

  **Реализация в заголовке:** [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-327) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34696)

  Источник: [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-327) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34696) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34696)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97674c07cd1f7721).

  <a id="reading-method-capi_97674c07cd1f7721"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34663)

  **Форма вызова [`dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34663):**

  ```lm2
  document.dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-174) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34653)

  Источник: [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-174) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34653) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34653)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7d4e7f1bedd051d).

  <a id="reading-method-capi_e7d4e7f1bedd051d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34602)

  **Форма вызова [`dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34602):**

  ```lm2
  document.dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-249) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34589)

  Источник: [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-249) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34589) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34589)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_178471c2c100863d).

  <a id="reading-method-capi_178471c2c100863d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34719)

  **Форма вызова [`dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34719):**

  ```lm2
  document.dom\libdom\dom_element_get_schema_type_info(input_element input_result)
  ```

  **Реализация в заголовке:** [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-282) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34711)

  Источник: [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-282) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34711) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34711)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55fff20364cef41d).

  <a id="reading-method-capi_55fff20364cef41d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34691)

  **Форма вызова [`dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34691):**

  ```lm2
  document.dom\libdom\dom_element_get_tag_name(input_element input_name)
  ```

  **Реализация в заголовке:** [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-101) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34683)

  Источник: [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-101) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34683) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34683)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f891be09c8fdb3a9).

  <a id="reading-method-capi_f891be09c8fdb3a9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L34617)

  **Форма вызова [`dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L34617):**

  ```lm2
  document.dom\libdom\dom_element_has_attribute(input_element input_name input_result)
  ```

  **Реализация в заголовке:** [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-261) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34607)

  Источник: [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-261) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34607) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34607)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1e133bc47d52fd59).

  <a id="reading-method-capi_1e133bc47d52fd59"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34547)

  **Форма вызова [`dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34547):**

  ```lm2
  document.dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
  ```

  **Реализация в заголовке:** [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-271) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34534)

  Источник: [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-271) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34534) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34534)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a1592bf093689cb).

  <a id="reading-method-capi_2a1592bf093689cb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L34678)

  **Форма вызова [`dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L34678):**

  ```lm2
  document.dom\libdom\dom_element_has_class(input_element input_name input_match)
  ```

  **Реализация в заголовке:** [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-338) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34668)

  Источник: [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-338) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34668) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34668)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6bc549fae862c4b).

  <a id="reading-method-capi_d6bc549fae862c4b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26804)

  function для реализации некоторых callback выбора libcss. Обратите внимание, что они не принимают ссылку на возвращаемый элемент, поэтому они называются UNSAFE, если вам требуется, чтобы возвращаемый элемент продолжал существовать после следующего раза, когда DOM получит возможность измениться.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26804):**

  ```lm2
  document.dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить именованный родительский узел

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1242)

  Источник: [element.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1232) · [element.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-349) · [LMX adapter: document.lm2:26791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26791)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fab0ecfb28b3dca3).

  <a id="reading-method-capi_fab0ecfb28b3dca3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26819)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26819):**

  ```lm2
  document.dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1274)

  Источник: [element.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1264) · [element.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-355) · [LMX adapter: document.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_777111b93bb54270).

  <a id="reading-method-capi_777111b93bb54270"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26833)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26833):**

  ```lm2
  document.dom\libdom\dom_element_parent_node(input_element input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывающая сторона несет ответственность за отмену возврата возвращаемого узла.

  </details>

  **Реализация C:** [element.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1306)

  Источник: [element.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=ru#line-1296) · [element.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-357) · [LMX adapter: document.lm2:26824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26824)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33c5b23bb0129325).

  <a id="reading-method-capi_33c5b23bb0129325"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L34451)

  **Форма вызова [`dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L34451):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute(input_element input_name)
  ```

  **Реализация в заголовке:** [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-130) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34443)

  Источник: [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-130) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34443) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ad16409dcfd34ee).

  <a id="reading-method-capi_7ad16409dcfd34ee"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34751)

  **Форма вызова [`dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34751):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-161) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  Источник: [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-161) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_77a855e42aa6513a).

  <a id="reading-method-capi_77a855e42aa6513a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34495)

  **Форма вызова [`dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34495):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
  ```

  **Реализация в заголовке:** [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-211) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34484)

  Источник: [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-211) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34484) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34484)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4610e6cd31d21006).

  <a id="reading-method-capi_4610e6cd31d21006"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L34480)

  **Форма вызова [`dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L34480):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute(input_element input_name input_value)
  ```

  **Реализация в заголовке:** [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-120) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34471)

  Источник: [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-120) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34471) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34471)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d065530cba1f768).

  <a id="reading-method-capi_0d065530cba1f768"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34761)

  **Форма вызова [`dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34761):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-150) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  Источник: [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-150) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4802ee0d0c1a0a1).

  <a id="reading-method-capi_b4802ee0d0c1a0a1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34771)

  **Форма вызова [`dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34771):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
  ```

  **Реализация в заголовке:** [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-237) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  Источник: [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-237) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34740)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d754cc492c3e88c7).

  <a id="reading-method-capi_d754cc492c3e88c7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34529)

  **Форма вызова [`dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34529):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
  ```

  **Реализация в заголовке:** [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-198) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34518)

  Источник: [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-198) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34518) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34518)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1b23f59e8844280).

  <a id="reading-method-capi_d1b23f59e8844280"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L34466)

  **Форма вызова [`dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L34466):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
  ```

  **Реализация в заголовке:** [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-292) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34456)

  Источник: [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-292) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34456) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34456)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85765c2336835ef0).

  <a id="reading-method-capi_85765c2336835ef0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34735)

  **Форма вызова [`dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34735):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
  ```

  **Реализация в заголовке:** [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-315) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34724)

  Источник: [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-315) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34724) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34724)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be09fde8d9fc661d).

  <a id="reading-method-capi_be09fde8d9fc661d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34513)

  **Форма вызова [`dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34513):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
  ```

  **Реализация в заголовке:** [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-303) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34500)

  Источник: [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=ru#line-303) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34500) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=ru#line-27) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34500)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31ec81eed244b2f3).

  <a id="reading-method-capi_31ec81eed244b2f3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L34969)

  **Форма вызова [`dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L34969):**

  ```lm2
  document.dom\libdom\dom_namednodemap_get_length(input_map input_length)
  ```

  <a id="worked-capi_a47c62e8957481e9"></a>
  **Пример на LMX · `dom_namednodemap_get_length`**

  Вызовем `dom_namednodemap_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_namednodemap_get_length(map length)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [namednodemap.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-119)

  Источник: [namednodemap.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-22) · [LMX adapter: document.lm2:34962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34962)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a47c62e8957481e9).

  <a id="reading-method-capi_a47c62e8957481e9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L35990)

  **Форма вызова [`dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L35990):**

  ```lm2
  document.dom\libdom\dom_namednodemap_ref(input_map)
  ```

  **Реализация C:** [namednodemap.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-84)

  Источник: [namednodemap.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-19) · [LMX adapter: document.lm2:35986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35986)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67b8bb3e99d85297).

  <a id="reading-method-capi_67b8bb3e99d85297"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L35995)

  **Форма вызова [`dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L35995):**

  ```lm2
  document.dom\libdom\dom_namednodemap_unref(input_map)
  ```

  **Реализация C:** [namednodemap.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=ru#line-98)

  Источник: [namednodemap.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=ru#line-20) · [LMX adapter: document.lm2:35986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35986)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7ff4f9866357609).

  <a id="reading-method-capi_f7ff4f9866357609"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

- [`document.dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L33864)

  **Форма вызова [`dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L33864):**

  ```lm2
  document.dom\libdom\dom_characterdata_append_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-88) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33856)

  Источник: [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-88) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33856) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d6d073720039507).

  <a id="reading-method-capi_1d6d073720039507"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L33927)

  **Форма вызова [`dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L33927):**

  ```lm2
  document.dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
  ```

  **Реализация в заголовке:** [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-107) · [LMX adapter: document.lm2:33917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33917)

  Источник: [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-107) · [LMX adapter: document.lm2:33917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33917)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94f5e5c5ccb9a247).

  <a id="reading-method-capi_94f5e5c5ccb9a247"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L33897)

  **Форма вызова [`dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L33897):**

  ```lm2
  document.dom\libdom\dom_characterdata_get_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-48) · [LMX adapter: document.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33889)

  Источник: [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-48) · [LMX adapter: document.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33889)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0af4432eb7753e86).

  <a id="reading-method-capi_0af4432eb7753e86"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L33884)

  **Форма вызова [`dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L33884):**

  ```lm2
  document.dom\libdom\dom_characterdata_get_length(input_cdata input_length)
  ```

  <a id="worked-capi_1194f2b573e84593"></a>
  **Пример на LMX · `dom_characterdata_get_length`**

  Вызовем `dom_characterdata_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_characterdata_get_length(cdata length)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация в заголовке:** [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-66) · [LMX adapter: document.lm2:33876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33876)

  Источник: [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-66) · [LMX adapter: document.lm2:33876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33876)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1194f2b573e84593).

  <a id="reading-method-capi_1194f2b573e84593"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L33912)

  **Форма вызова [`dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L33912):**

  ```lm2
  document.dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-97) · [LMX adapter: document.lm2:33902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33902)

  Источник: [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-97) · [LMX adapter: document.lm2:33902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33902) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d64ac7982c61ce89).

  <a id="reading-method-capi_d64ac7982c61ce89"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L33944)

  **Форма вызова [`dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L33944):**

  ```lm2
  document.dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-118) · [LMX adapter: document.lm2:33932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33932)

  Источник: [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-118) · [LMX adapter: document.lm2:33932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33932) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f46d35ec78ba941).

  <a id="reading-method-capi_4f46d35ec78ba941"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L33871)

  **Форма вызова [`dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L33871):**

  ```lm2
  document.dom\libdom\dom_characterdata_set_data(input_cdata input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-57) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33856)

  Источник: [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-57) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33856)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e0c709e54be2d98).

  <a id="reading-method-capi_2e0c709e54be2d98"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L33961)

  **Форма вызова [`dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L33961):**

  ```lm2
  document.dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
  ```

  **Реализация в заголовке:** [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-75) · [LMX adapter: document.lm2:33949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33949)

  Источник: [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=ru#line-75) · [LMX adapter: document.lm2:33949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33949) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5678a36a5da6eeb7).

  <a id="reading-method-capi_5678a36a5da6eeb7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L35448)

  **Форма вызова [`dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L35448):**

  ```lm2
  document.dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
  ```

  **Реализация в заголовке:** [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-42) · [LMX adapter: document.lm2:35440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35440)

  Источник: [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-42) · [LMX adapter: document.lm2:35440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35440)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3f378121215aeb05).

  <a id="reading-method-capi_3f378121215aeb05"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35461)

  **Форма вызова [`dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35461):**

  ```lm2
  document.dom\libdom\dom_text_get_whole_text(input_text input_result)
  ```

  **Реализация в заголовке:** [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-53) · [LMX adapter: document.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35453)

  Источник: [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-53) · [LMX adapter: document.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35453)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c86af1b45672283).

  <a id="reading-method-capi_7c86af1b45672283"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35435)

  **Форма вызова [`dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35435):**

  ```lm2
  document.dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
  ```

  **Реализация в заголовке:** [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-61) · [LMX adapter: document.lm2:35424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35424)

  Источник: [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-61) · [LMX adapter: document.lm2:35424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35424) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8d42cd875f5abd9).

  <a id="reading-method-capi_a8d42cd875f5abd9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L35476)

  **Форма вызова [`dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L35476):**

  ```lm2
  document.dom\libdom\dom_text_split_text(input_text input_offset input_result)
  ```

  **Реализация в заголовке:** [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-33) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35466)

  Источник: [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=ru#line-33) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35466)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d04e245d860c7aed).

  <a id="reading-method-capi_d04e245d860c7aed"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

- [`document.dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27704)

  **Форма вызова [`dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27704):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
  ```

  **Реализация через макрос:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-210) · [тело макроса: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-174)

  Источник: [html_basefont_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27696)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0edc7dc2d3bcf1a1).

  <a id="reading-method-capi_0edc7dc2d3bcf1a1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27716)

  **Форма вызова [`dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27716):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
  ```

  **Реализация через макрос:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-211) · [тело макроса: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-174)

  Источник: [html_basefont_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:27708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27708)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_07d69b9359414724).

  <a id="reading-method-capi_07d69b9359414724"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27691)

  Получить свойство ширины

  **Форма вызова [`dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27691):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
  ```

  **Реализация C:** [html_basefont_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-92)

  Источник: [html_basefont_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-87) · [html_basefont_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4bb710229128f42f).

  <a id="reading-method-capi_4bb710229128f42f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27666)

  **Форма вызова [`dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27666):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
  ```

  **Реализация через макрос:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-210) · [тело макроса: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-191)

  Источник: [html_basefont_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:27658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27658)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0a9aa90cf2bd5587).

  <a id="reading-method-capi_0a9aa90cf2bd5587"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27678)

  **Форма вызова [`dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27678):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
  ```

  **Реализация через макрос:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-211) · [тело макроса: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-191)

  Источник: [html_basefont_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:27670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27670)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_74f486afd300f24d).

  <a id="reading-method-capi_74f486afd300f24d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27729)

  Установите свойство ширины

  **Форма вызова [`dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27729):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
  ```

  <a id="worked-capi_4f78f3014bcacf6b"></a>
  **Пример на LMX · `dom_html_base_font_element_set_size`**

  Вызовем `dom_html_base_font_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_base_font_element_set_size(element size)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_basefont_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-104)

  Источник: [html_basefont_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=ru#line-99) · [html_basefont_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:27721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27721)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f78f3014bcacf6b).

  <a id="reading-method-capi_4f78f3014bcacf6b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27887)

  **Форма вызова [`dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27887):**

  ```lm2
  document.dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
  ```

  **Реализация через макрос:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-188) · [тело макроса: html_br_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-151)

  Источник: [html_br_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:27880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27880)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52f2fff9419da087).

  <a id="reading-method-capi_52f2fff9419da087"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27875)

  **Форма вызова [`dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27875):**

  ```lm2
  document.dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
  ```

  **Реализация через макрос:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-188) · [тело макроса: html_br_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=ru#line-168)

  Источник: [html_br_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27868)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a59a8367e7a42c29).

  <a id="reading-method-capi_a59a8367e7a42c29"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28065)

  **Форма вызова [`dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28065):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
  ```

  **Реализация C:** [html_canvas_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-184)

  Источник: [html_canvas_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:28058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28058)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7506bc762961fdf0).

  <a id="reading-method-capi_7506bc762961fdf0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28077)

  API function

  **Форма вызова [`dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28077):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
  ```

  **Реализация C:** [html_canvas_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-152)

  Источник: [html_canvas_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-148) · [html_canvas_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:28069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28069)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3bdd9f33eab8b617).

  <a id="reading-method-capi_3bdd9f33eab8b617"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28042)

  **Форма вызова [`dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28042):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
  ```

  **Реализация C:** [html_canvas_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-206)

  Источник: [html_canvas_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:28035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28035)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43cb1eeaa0103340).

  <a id="reading-method-capi_43cb1eeaa0103340"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28053)

  **Форма вызова [`dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28053):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
  ```

  **Реализация C:** [html_canvas_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=ru#line-174)

  Источник: [html_canvas_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:28046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28046)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1262434212fc57ac).

  <a id="reading-method-capi_1262434212fc57ac"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28151)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28151):**

  ```lm2
  document.dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_directory_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-94)

  Источник: [html_directory_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-87) · [html_directory_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30bb81c92eebf48d).

  <a id="reading-method-capi_30bb81c92eebf48d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28137)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28137):**

  ```lm2
  document.dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_directory_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-108)

  Источник: [html_directory_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=ru#line-101) · [html_directory_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28128)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0541ef510d5f5a79).

  <a id="reading-method-capi_0541ef510d5f5a79"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175)

  **Форма вызова [`dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175):**

  ```lm2
  document.dom\libdom\dom_html_div_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-187) · [тело макроса: html_div_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-150)

  Источник: [html_div_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28168)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1034ffc9327b81f8).

  <a id="reading-method-capi_1034ffc9327b81f8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28163)

  **Форма вызова [`dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28163):**

  ```lm2
  document.dom\libdom\dom_html_div_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-187) · [тело макроса: html_div_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=ru#line-167)

  Источник: [html_div_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28156)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b573cc7c1b2bf65).

  <a id="reading-method-capi_8b573cc7c1b2bf65"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28203)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28203):**

  ```lm2
  document.dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_dlist_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-94)

  Источник: [html_dlist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-87) · [html_dlist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28194)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7734260b7dfbc7c7).

  <a id="reading-method-capi_7734260b7dfbc7c7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28189)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28189):**

  ```lm2
  document.dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_dlist_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-108)

  Источник: [html_dlist_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=ru#line-101) · [html_dlist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0571ac96515a62ae).

  <a id="reading-method-capi_0571ac96515a62ae"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28433)

  **Форма вызова [`dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28433):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_color(input_ele input_color)
  ```

  **Реализация через макрос:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-188) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28426)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ccd0616aff9f3258).

  <a id="reading-method-capi_ccd0616aff9f3258"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28444)

  **Форма вызова [`dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28444):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_face(input_ele input_face)
  ```

  **Реализация через макрос:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-189) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:28437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28437)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d14c0149a7e3d9b).

  <a id="reading-method-capi_5d14c0149a7e3d9b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28455)

  **Форма вызова [`dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28455):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-190) · [тело макроса: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-151)

  Источник: [html_font_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:28448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c6615621f33c405b).

  <a id="reading-method-capi_c6615621f33c405b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28399)

  **Форма вызова [`dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28399):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_color(input_ele input_color)
  ```

  **Реализация через макрос:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-188) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28392)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e47ac0d09da1a4d7).

  <a id="reading-method-capi_e47ac0d09da1a4d7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28410)

  **Форма вызова [`dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28410):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_face(input_ele input_face)
  ```

  **Реализация через макрос:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-189) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:28403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28403)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8f7589cf5ffd6df).

  <a id="reading-method-capi_e8f7589cf5ffd6df"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28421)

  **Форма вызова [`dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28421):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-190) · [тело макроса: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=ru#line-168)

  Источник: [html_font_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:28414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28414)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d3a50cd451e126ca).

  <a id="reading-method-capi_d3a50cd451e126ca"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28866)

  **Форма вызова [`dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28866):**

  ```lm2
  document.dom\libdom\dom_html_heading_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-187) · [тело макроса: html_heading_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-150)

  Источник: [html_heading_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28859)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d1656782be4e8c1).

  <a id="reading-method-capi_2d1656782be4e8c1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28854)

  **Форма вызова [`dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28854):**

  ```lm2
  document.dom\libdom\dom_html_heading_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-187) · [тело макроса: html_heading_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=ru#line-167)

  Источник: [html_heading_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28847)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a7a6024aa0629e6).

  <a id="reading-method-capi_3a7a6024aa0629e6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28951)

  **Форма вызова [`dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28951):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-216) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:28944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28944)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1abaed40a53ea318).

  <a id="reading-method-capi_1abaed40a53ea318"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28928)

  Получите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28928):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
  ```

  **Реализация C:** [html_hr_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-94)

  Источник: [html_hr_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-87) · [html_hr_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28919)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2bff823caddce32d).

  <a id="reading-method-capi_2bff823caddce32d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28962)

  **Форма вызова [`dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28962):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_size(input_element input_size)
  ```

  **Реализация через макрос:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-215) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:28955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28955)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ec9ee0c6585beed3).

  <a id="reading-method-capi_ec9ee0c6585beed3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28940)

  **Форма вызова [`dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28940):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
  ```

  **Реализация через макрос:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-217) · [тело макроса: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-178)

  Источник: [html_hr_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:28933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28933)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12ea7eb98d1cfbc2).

  <a id="reading-method-capi_12ea7eb98d1cfbc2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28914)

  **Форма вызова [`dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28914):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-216) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:28907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28907)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f954e5e74ae7a70).

  <a id="reading-method-capi_6f954e5e74ae7a70"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28880)

  Установите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28880):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
  ```

  **Реализация C:** [html_hr_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-108)

  Источник: [html_hr_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-101) · [html_hr_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28871)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9827d1b750fce76).

  <a id="reading-method-capi_c9827d1b750fce76"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28892)

  **Форма вызова [`dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28892):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
  ```

  **Реализация через макрос:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-215) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28885)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b2d5728f392a516).

  <a id="reading-method-capi_6b2d5728f392a516"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28903)

  **Форма вызова [`dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28903):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
  ```

  **Реализация через макрос:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-217) · [тело макроса: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=ru#line-195)

  Источник: [html_hr_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:28896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28896)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a84edb39711baccc).

  <a id="reading-method-capi_a84edb39711baccc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29899)

  **Форма вызова [`dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29899):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
  ```

  **Реализация через макрос:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-184) · [тело макроса: html_isindex_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-148)

  Источник: [html_isindex_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:29892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29892)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9293c2578e0adf88).

  <a id="reading-method-capi_9293c2578e0adf88"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29887)

  **Форма вызова [`dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29887):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
  ```

  **Реализация через макрос:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-184) · [тело макроса: html_isindex_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-165)

  Источник: [html_isindex_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:29880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29880)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f515a745ad74de).

  <a id="reading-method-capi_f2f515a745ad74de"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30022)

  **Форма вызова [`dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30022):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
  ```

  **Реализация через макрос:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-222) · [тело макроса: html_legend_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-185)

  Источник: [html_legend_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:30015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30015)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b409000bba9f9df5).

  <a id="reading-method-capi_b409000bba9f9df5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30033)

  **Форма вызова [`dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30033):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_align(input_element input_align)
  ```

  **Реализация C:** [html_legend_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-225)

  Источник: [html_legend_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-28) · [LMX adapter: document.lm2:30026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30026)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e46ffbce9863e02a).

  <a id="reading-method-capi_e46ffbce9863e02a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29996)

  **Форма вызова [`dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29996):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
  ```

  **Реализация через макрос:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-222) · [тело макроса: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-202)

  Источник: [html_legend_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:29989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29989)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70b2d557b411a381).

  <a id="reading-method-capi_70b2d557b411a381"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29985)

  **Форма вызова [`dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29985):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
  ```

  **Реализация через макрос:** [html_legend_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-223) · [тело макроса: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-202)

  Источник: [html_legend_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-31) · [LMX adapter: document.lm2:29978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29978)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d3b3942eee1b96).

  <a id="reading-method-capi_36d3b3942eee1b96"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30083)

  **Форма вызова [`dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30083):**

  ```lm2
  document.dom\libdom\dom_html_li_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-211) · [тело макроса: html_li_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-174)

  Источник: [html_li_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30076)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb6078bd07e44dbf).

  <a id="reading-method-capi_bb6078bd07e44dbf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30059)

  Получить значение свойства

  **Форма вызова [`dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30059):**

  ```lm2
  document.dom\libdom\dom_html_li_element_get_value(input_ele input_value)
  ```

  **Реализация C:** [html_li_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-92)

  Источник: [html_li_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-87) · [html_li_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:30051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30051)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0521480ab0582fd7).

  <a id="reading-method-capi_0521480ab0582fd7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Форма вызова [`dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document.dom\libdom\dom_html_li_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-211) · [тело макроса: html_li_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-191)

  Источник: [html_li_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-28) · [LMX adapter: document.lm2:30064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cab307926b1f108).

  <a id="reading-method-capi_2cab307926b1f108"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30046)

  Установите значение свойства

  **Форма вызова [`dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30046):**

  ```lm2
  document.dom\libdom\dom_html_li_element_set_value(input_ele input_value)
  ```

  **Реализация C:** [html_li_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-104)

  Источник: [html_li_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=ru#line-99) · [html_li_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:30038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30038)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c1556691d23648a).

  <a id="reading-method-capi_0c1556691d23648a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30355)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30355):**

  ```lm2
  document.dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_menu_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-94)

  Источник: [html_menu_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-87) · [html_menu_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:30346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30346)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31025f73f526ada3).

  <a id="reading-method-capi_31025f73f526ada3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30341)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30341):**

  ```lm2
  document.dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_menu_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-108)

  Источник: [html_menu_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=ru#line-101) · [html_menu_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:30332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b3e802bbe7b39a0).

  <a id="reading-method-capi_6b3e802bbe7b39a0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30480)

  **Форма вызова [`dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30480):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
  ```

  **Реализация через макрос:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-188) · [тело макроса: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-151)

  Источник: [html_mod_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:30473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30473)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83bb31acadd4ec2f).

  <a id="reading-method-capi_83bb31acadd4ec2f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30491)

  **Форма вызова [`dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30491):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
  ```

  **Реализация через макрос:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-189) · [тело макроса: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-151)

  Источник: [html_mod_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:30484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30484)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e19d3891d29e9588).

  <a id="reading-method-capi_e19d3891d29e9588"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30457)

  **Форма вызова [`dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30457):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
  ```

  **Реализация через макрос:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-188) · [тело макроса: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-168)

  Источник: [html_mod_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30450)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b25532eca33301d4).

  <a id="reading-method-capi_b25532eca33301d4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30468)

  **Форма вызова [`dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30468):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
  ```

  **Реализация через макрос:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-189) · [тело макроса: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=ru#line-168)

  Источник: [html_mod_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:30461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30461)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c34e5c5b5f949d95).

  <a id="reading-method-capi_c34e5c5b5f949d95"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30960)

  Получите компактное свойство

  **Форма вызова [`dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30960):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_olist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-92)

  Источник: [html_olist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-87) · [html_olist_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:30952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_627845216757a3d8).

  <a id="reading-method-capi_627845216757a3d8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30935)

  Начало Недвижимость

  **Форма вызова [`dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30935):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
  ```

  **Реализация C:** [html_olist_element.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-116)

  Источник: [html_olist_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-111) · [html_olist_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a36ed829811be4).

  <a id="reading-method-capi_23a36ed829811be4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30972)

  **Форма вызова [`dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30972):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-235) · [тело макроса: html_olist_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-198)

  Источник: [html_olist_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30965)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_84c97fa240693846).

  <a id="reading-method-capi_84c97fa240693846"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30922)

  Установите компактное свойство

  **Форма вызова [`dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30922):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_olist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-104)

  Источник: [html_olist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-99) · [html_olist_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30914)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8608881e7ec0779b).

  <a id="reading-method-capi_8608881e7ec0779b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30909)

  Установите начальное свойство

  **Форма вызова [`dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30909):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
  ```

  **Реализация C:** [html_olist_element.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-128)

  Источник: [html_olist_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-123) · [html_olist_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:30901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30901)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8edcbe65c25e0f9e).

  <a id="reading-method-capi_8edcbe65c25e0f9e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30947)

  **Форма вызова [`dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30947):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-235) · [тело макроса: html_olist_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=ru#line-215)

  Источник: [html_olist_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:30940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30940)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56028b3332958680).

  <a id="reading-method-capi_56028b3332958680"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31012)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31012):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
  ```

  **Реализация C:** [html_opt_group_element.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-97)

  Источник: [html_opt_group_element.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-90) · [html_opt_group_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:31003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2809e42120f79bc3).

  <a id="reading-method-capi_2809e42120f79bc3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31024)

  **Форма вызова [`dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31024):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
  ```

  **Реализация через макрос:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-218) · [тело макроса: html_opt_group_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-181)

  Источник: [html_opt_group_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:31017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31017)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d80d1b6826934ae).

  <a id="reading-method-capi_4d80d1b6826934ae"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30986)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30986):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
  ```

  **Реализация C:** [html_opt_group_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-111)

  Источник: [html_opt_group_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-104) · [html_opt_group_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30977)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_711d37fbaef524e9).

  <a id="reading-method-capi_711d37fbaef524e9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30998)

  **Форма вызова [`dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30998):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
  ```

  **Реализация через макрос:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-218) · [тело макроса: html_opt_group_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=ru#line-198)

  Источник: [html_opt_group_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:30991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30991)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0900db0ebfb5e66d).

  <a id="reading-method-capi_0900db0ebfb5e66d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31282)

  **Форма вызова [`dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31282):**

  ```lm2
  document.dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-187) · [тело макроса: html_paragraph_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-150)

  Источник: [html_paragraph_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:31275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31275)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d331d9a9e74d1387).

  <a id="reading-method-capi_d331d9a9e74d1387"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31270)

  **Форма вызова [`dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31270):**

  ```lm2
  document.dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-187) · [тело макроса: html_paragraph_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=ru#line-167)

  Источник: [html_paragraph_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:31263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31263)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24853993c2922203).

  <a id="reading-method-capi_24853993c2922203"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31398)

  Получить свойство ширины

  **Форма вызова [`dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31398):**

  ```lm2
  document.dom\libdom\dom_html_pre_element_get_width(input_element input_width)
  ```

  **Реализация C:** [html_pre_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-92)

  Источник: [html_pre_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-87) · [html_pre_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:31390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31390)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_59e9bc499e30e9f1).

  <a id="reading-method-capi_59e9bc499e30e9f1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31385)

  Установите свойство ширины

  **Форма вызова [`dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31385):**

  ```lm2
  document.dom\libdom\dom_html_pre_element_set_width(input_element input_width)
  ```

  **Реализация C:** [html_pre_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-104)

  Источник: [html_pre_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=ru#line-99) · [html_pre_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:31377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31377)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e8e71714324d2a8).

  <a id="reading-method-capi_8e8e71714324d2a8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31422)

  **Форма вызова [`dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31422):**

  ```lm2
  document.dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
  ```

  **Реализация через макрос:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-187) · [тело макроса: html_quote_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-150)

  Источник: [html_quote_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:31415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf03b70c1c4007fe).

  <a id="reading-method-capi_bf03b70c1c4007fe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31410)

  **Форма вызова [`dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31410):**

  ```lm2
  document.dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
  ```

  **Реализация через макрос:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-187) · [тело макроса: html_quote_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=ru#line-167)

  Источник: [html_quote_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e34944334faae38).

  <a id="reading-method-capi_2e34944334faae38"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33495)

  Получите компактное свойство

  **Форма вызова [`dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33495):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_ulist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-92)

  Источник: [html_ulist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-87) · [html_ulist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:33487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33487)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a21269799c0bc0f).

  <a id="reading-method-capi_5a21269799c0bc0f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33507)

  **Форма вызова [`dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33507):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-211) · [тело макроса: html_ulist_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-174)

  Источник: [html_ulist_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:33500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33500)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b4dad24fbf5bdd1).

  <a id="reading-method-capi_0b4dad24fbf5bdd1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33470)

  Установите компактное свойство

  **Форма вызова [`dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33470):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
  ```

  **Реализация C:** [html_ulist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-104)

  Источник: [html_ulist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-99) · [html_ulist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:33462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33462)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_421dbc6c33a34347).

  <a id="reading-method-capi_421dbc6c33a34347"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33482)

  **Форма вызова [`dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33482):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-211) · [тело макроса: html_ulist_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=ru#line-191)

  Источник: [html_ulist_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:33475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33475)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_99a536cc6e6a2cc9).

  <a id="reading-method-capi_99a536cc6e6a2cc9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L26606)

  Пройдите по поддереву DOM.

  **Результат:** false для досрочного прекращения ходьбы, в противном случае — true.

  **Форма вызова [`libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L26606):**

  ```lm2
  document.dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс описан в include/dom/walk.h

  </details>

  **Реализация C:** [walk.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=ru#line-50)

  Источник: [walk.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=ru#line-49) · [walk.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fwalk.h&lang=ru#line-50) · [LMX adapter: document.lm2:26593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26593)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40613bca4daeaf).

  <a id="reading-method-capi_8a40613bca4daeaf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
