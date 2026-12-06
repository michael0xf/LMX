# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96098) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `cur`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `recursive` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L101375)

  Copy a document. If recursive, the content tree will be copied too as well as DTD, namespaces and entities.

  **Результат:** the copied document or NULL if a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyDoc(doc := input_doc; recursive := input_recursive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4308) · [tree.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_362d2ee17578207c).

- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L107693)

  Copy a namespace.

  **Результат:** the copied namespace or NULL if a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNamespace(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3608) · [tree.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b007b1501d98a2a).

- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L107700)

  Copy a namespace list.

  **Результат:** the head of the copied list or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNamespaceList(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3630) · [tree.h:1200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a687f9584769418f).

- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L102774)

  Copy a node.

  **Результат:** the copied node or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNode(node := input_node; recursive := input_recursive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4128) · [tree.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6b30f8cf82abf26).

- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L107570)

  Copy a node list and all children.

  **Результат:** the head of the copied list or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNodeList(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4190) · [tree.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbfff7a2776f7d24).

- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L102820)

  Create a copy of the attribute. This function sets the parent pointer of the copy to `target` but doesn't set the attribute on the target element. Users should consider to set the attribute by calling #xmlAddChild afterwards or reset the parent pointer to NULL.

  **Результат:** the copied attribute or NULL if a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyProp(target := input_target; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3779) · [tree.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1a3aab78f856a88).

- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L102829)

  Create a copy of an attribute list. This function sets the parent pointers of the copied attributes to `target` but doesn't set the attributes on the target element.

  **Результат:** the head of the copied list or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyPropList(target := input_target; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3796) · [tree.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_decbb92826787090).

- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L107131)

  Free a document including all children and associated DTDs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeDoc(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L917) · [tree.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58eee0b058b54235).

- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L107533)

  Free a node including all the children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNode(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3409) · [tree.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf6bdbf4393c2e37).

- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L107539)

  Free a node list including all children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNodeList(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3322) · [tree.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_210620a1046dbd97).

- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L107709)

  Free an xmlNs object.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNs(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L589) · [tree.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa34eab07bf93660).

- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L107715)

  Free a list of xmlNs objects.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNsList(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L604) · [tree.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_810a66e05e377a6c).

- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L106869)

  Free an attribute including all children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeProp(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1678) · [tree.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7c60e24626d7b66a).

- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L106875)

  Free an attribute list including all children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreePropList(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1662) · [tree.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fc5fa3e0cde695c5).

- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L101163)

  Create a CDATA section node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCDataBlock(doc := input_doc; content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2370) · [tree.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_643fd01d692fad97).

- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L101147)

  Create an empty entity reference node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCharRef(doc := input_doc; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2159) · [tree.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6910af5cb1030580).

- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L102966)

  Create a new child element and append it to a parent element.

  **Результат:** a pointer to the new node object or NULL if arguments
  are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewChild(parent := input_parent; ns := input_ns; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2654) · [tree.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_233de1a197a957ff).

- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L96691)

  Use of this function is DISCOURAGED in favor of #xmlNewDocComment.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewComment(content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2332) · [tree.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4f77305ad0a6b04).

- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L97124)

  Creates a new XML document. If version is NULL, `"1.0"` is used.

  **Результат:** a new document or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDoc(version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L873) · [tree.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_612297b875ffd79a).

- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L101086)

  Create a comment node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocComment(doc := input_doc; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2406) · [tree.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfc52e4f8a7ce335).

- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L107153)

  Create a document fragment node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocFragment(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2000) · [tree.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_945ac14c1292e53b).

- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L101735)

  Creating new nodes.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocNode(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1874) · [tree.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1030)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_117267ba699ea44c).

- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L101763)

  Create an element node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocNodeEatName(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1928) · [tree.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_623c92447acb685b).

- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L101263)

  Create a processing instruction object.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocPI(doc := input_doc; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1743) · [tree.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa7c61aad075ca7d).

- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L101278)

  Create an attribute node.

  **Результат:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocProp(doc := input_doc; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1606) · [tree.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L998)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8368aa78900eeb54).

- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L101745)

  Create an element node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocRawNode(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1963) · [tree.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_026fec5d18c4ade0).

- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L98724)

  Create a new text node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocText(doc := input_doc; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2260) · [tree.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3e60398fafe5fec).

- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L101172)

  Create a new text node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocTextLen(doc := input_doc; content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2314) · [tree.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4806befefb8d720c).

- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L103008)

  Create an element node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNode(ns := input_ns; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1806) · [tree.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de4d722575bfbf6d).

- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L103022)

  Create an element node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNodeEatName(ns := input_ns; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1821) · [tree.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81da2fd7c7441b17).

- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L102611)

  Create a new namespace. For a default namespace, `prefix` should be NULL. The namespace URI in `href` is not checked. You should make sure to pass a valid URI.

  **Результат:** a new namespace pointer or NULL if arguments are invalid,
  the prefix is already in use or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNs(node := input_node; href := input_href; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L500) · [tree.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_85ce1f72e8fc56ca).

- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L102939)

  Create an attribute node.

  **Результат:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNsProp(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1554) · [tree.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ae9c86d7615a1b5).

- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L102994)

  Create an attribute node.

  **Результат:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNsPropEatName(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1581) · [tree.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a6ab7d1dfb54753).

- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L96766)

  Create a processing instruction node.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewPI(name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1791) · [tree.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1064)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbca59987603ebe6).

- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L102626)

  Create an attribute node.

  **Результат:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewProp(node := input_node; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1529) · [tree.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e591237b2c542fda).

- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L98761)

  Create a new entity reference node, linking the result with the entity in `doc` if found.

  **Результат:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewReference(doc := input_doc; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2197) · [tree.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7e8d4021d11e9c26).

- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L96698)

  Create a text node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewText(content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2027) · [tree.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7aa8315f405f0aaa).

- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L102976)

  Create a new child element and append it to a parent element.

  **Результат:** a pointer to the new node object or NULL if arguments
  are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextChild(parent := input_parent; ns := input_ns; name := input_name; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2065) · [tree.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4896354661031693).

- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L98478)

  Create a new text node.

  **Результат:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextLen(content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2277) · [tree.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ca2a367d122b4fb).

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L107629)

  Unlink `cur` and append it to the children of `parent`.

  **Результат:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddChild(parent := input_parent; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3052) · [tree.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e810c89c2d8f8eed).

- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L107637)

  Append a node list to another node.

  **Результат:** the last child or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddChildList(parent := input_parent; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2977) · [tree.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a3b623e67a4d18fe).

- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L107506)

  Unlinks `cur` and inserts it as next sibling after `prev`.

  **Результат:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddNextSibling(cur := input_cur; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2876) · [tree.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d022b4a751bace1).

- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L107515)

  Unlinks `cur` and inserts it as previous sibling before `next`.

  **Результат:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddPrevSibling(cur := input_cur; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2905) · [tree.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a7fc318d1ffc2d3).

- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L107524)

  Unlinks `cur` and inserts it as last sibling of `node`.

  **Результат:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddSibling(cur := input_cur; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2934) · [tree.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_82ef6d6387bca684).

- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L100939)

  Fix up namespaces before moving a node.

  **Результат:** 0 if the operation succeeded,
  1 if a node of unsupported type was given,
  2 if a node of not yet supported type was given and
  -1 on API/internal errors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapAdoptNode(ctxt := input_ctxt; sourceDoc := input_sourceDoc; node := input_node; destDoc := input_destDoc; destParent := input_destParent; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:8731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8731) · [tree.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f431d60a2e69a6d4).

- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L100963)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapCloneNode(ctxt := input_ctxt; sourceDoc := input_sourceDoc; node := input_node; clonedNode := input_clonedNode; destDoc := input_destDoc; destParent := input_destParent; deep := input_deep; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a45bf50ceda98da).

- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L100977)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapReconcileNamespaces(ctxt := input_ctxt; elem := input_elem; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf53da052fbdc93f).

- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L100916)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapRemoveNode(ctxt := input_ctxt; doc := input_doc; node := input_node; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2d270488828b092c).

- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L101525)

  Namespace handling.

  **Результат:** 0 on success or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReconciliateNs(doc := input_doc; tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5989) · [tree.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_154a0b6a8da96057).

- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L107597)

  Unlink the old node. If `cur` is provided, it is unlinked and inserted in place of `old`.

  **Результат:** `old` or NULL if arguments are invalid or a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReplaceNode(old := input_old; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3542) · [tree.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e14a8dc91065243).

- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L102844)

  Associate all subtrees in `list` with a new document.

  **Результат:** 0 on success. If a memory allocation fails, returns -1.
  All subtrees will be updated on failure but some strings
  may be lost.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetListDoc(list := input_list; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2623) · [tree.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3de11931247e3).

- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L102858)

  Associate all nodes in a tree with a new document.

  **Результат:** 0 on success. If a memory allocation fails, returns -1.
  The whole tree will be updated on failure but some strings
  may be lost.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetTreeDoc(tree := input_tree; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:2569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2569) · [tree.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e58a70a53e13e6f5).

- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L107545)

  Unlink a node from its tree.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnlinkNode(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3509) · [tree.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7632ec53cad426f).

### Атрибуты, пространства имён и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `buf`, `buffer`, `data`, `string`, `l` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L100563)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAttrSerializeTxtContent(buf := input_buf; doc := input_doc; attr := input_attr; string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10b95cb24a3d620a).

- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L96607)

  A few public routines for xmlBuf. As those are expected to be used mostly internally the bulk of the routines are internal in buf.h

  **Результат:** the internal content or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufContent(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L355) · [tree.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4a27e3ad0e5b2275).

- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L100338)

  Append the string value of a node to `buf`. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Результат:** 0 in case of success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufGetNodeContent(buf := input_buf; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5191) · [tree.h:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_38c358ab9c666103).

- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L96619)

  Get pointer into buffer content.

  **Результат:** the internal content

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferContent(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L931) · [tree.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c9c1519b020cc15a).

- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L100496)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferSetAllocationScheme(buf := input_buf; scheme := input_scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06d777ba0c1ebf75).

- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L98359)

  Build a QName from prefix and local name.

  **Результат:** the new string which must be freed by the caller if different from
  `memory` and `ncname` or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildQName(ncname := input_ncname; prefix := input_prefix; memory := input_memory; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L154) · [tree.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L957)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_31a3ba2f5777c1fb).

- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L106401)

  Get the buffer allocation scheme.

  **Результат:** the current allocation scheme

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetBufferAllocationScheme()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [buf.c:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L634) · [tree.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ad5f505f91d61f).

- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L98926)

  Look up the value of an element's attribute.

  **Результат:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNoNsProp(node := input_node; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6403) · [tree.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13a976b1f496095).

- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L97230)

  Build a structure based Path for the given node

  **Результат:** the new path or NULL in case of error. The caller must free
  the returned string

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNodePath(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4450) · [tree.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_20fe6e352dc588d8).

- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L98710)

  Find all in-scope namespaces of a node.

  **Результат:** a NULL terminated array of namespace pointers that must
  be freed by the caller or NULL if no namespaces were found or
  a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsList(doc := input_doc; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5578) · [tree.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a080036cde7666a3).

- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L98824)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsListSafe(doc := input_doc; node := input_node; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2b41c5357b82bf4).

- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L98898)

  Look up the value of an element's attribute.

  **Результат:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsProp(node := input_node; name := input_name; nameSpace := input_nameSpace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6433) · [tree.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8281eaee4990e73).

- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L98934)

  Look up the value of an element's attribute.

  **Результат:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetProp(node := input_node; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6373) · [tree.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eda37b504d2f9dd3).

- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L98883)

  Search for an attribute of an element.

  **Результат:** the attribute or the attribute declaration or NULL if
  neither was found. Also returns NULL if a memory allocation failed
  making this function unreliable.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHasNsProp(node := input_node; name := input_name; nameSpace := input_nameSpace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6314) · [tree.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b21980932d1a9fcd).

- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L98913)

  Search for an attribute of an element.

  **Результат:** the attribute or the attribute declaration or NULL if
  neither was found. Also returns NULL if a memory allocation failed,
  making this function unreliable.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHasProp(node := input_node; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6264) · [tree.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af0b5befaa7e28a).

- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L102496)

  Insert data in the ordered list at the beginning for this value

  **Результат:** 0 in case of success, 1 in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListInsert(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L243) · [list.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8bdb11ba485aaa1c).

- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L102649)

  Append the extra substring to the node content.

  **Результат:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeAddContent(cur := input_cur; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5454) · [tree.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc0583d9d7c5b24a).

- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L102723)

  Append the extra substring to the node content.

  **Результат:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeAddContentLen(cur := input_cur; content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5404) · [tree.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c1a29d6c5171b1e0).

- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L100485)

  Append the string value of a node to `buffer`. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Результат:** 0 in case of success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeBufGetContent(buffer := input_buffer; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5098) · [tree.h:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e27155650db86d27).

- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L98696)

  See #xmlNodeGetBaseSafe. This function doesn't allow to distinguish memory allocation failures from a non-existing base.

  **Результат:** a pointer to the base URL, or NULL if not found
  It's up to the caller to free the memory with #xmlFree.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetBase(doc := input_doc; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5081) · [tree.h:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68bf15bda58e9a97).

- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L98810)

  Searches for the base URI. The code should work on both XML and HTML document even if base mechanisms are completely different. It returns the base as defined in RFC 2396 sections "5.1.1. Base URI within Document Content" and "5.1.2. Base URI from the Encapsulating Entity". However it does not return the document base (5.1.3), use `doc->URL` in this case.

  **Результат:** 0 in case of success, 1 if a URI or argument is invalid, -1 if a
  memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetBaseSafe(doc := input_doc; cur := input_cur; baseOut := input_baseOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4965) · [tree.h:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ddc52ad64555798).

- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L97182)

  Returns the string value of a node. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Результат:** a new string or NULL if arguments are invalid or a
  memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetContent(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5243) · [tree.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_207febc115002191).

- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L97190)

  Find the `xml:lang` of a node.

  **Результат:** a pointer to the lang value, or NULL if not found
  It's up to the caller to free the memory with #xmlFree.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetLang(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4760) · [tree.h:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9652c9315852e7e5).

- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L97170)

  Find the `xml:space` of a node.

  **Результат:** -1 if xml:space is not inherited, 0 if "default", 1 if "preserve"

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetSpacePreserve(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4827) · [tree.h:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b0e69b27be3bec73).

- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L97219)

  Check whether the node is a text node.

  **Результат:** 1 if yes, 0 if no

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeIsText(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6613) · [tree.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d34cc029fb98d2ef).

- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L102694)

  Set (or reset) the base URI of a node, i.e. the value of the `xml:base` attribute.

  **Результат:** 0 on success, -1 on error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetBase(cur := input_cur; uri := input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4912) · [tree.h:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c788e92078ff3b15).

- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L102657)

  Replace the text content of a node.

  **Результат:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetContent(cur := input_cur; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5365) · [tree.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24e421ca2ac13082).

- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L102732)

  See #xmlNodeSetContent.

  **Результат:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetContentLen(cur := input_cur; content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5391) · [tree.h:1255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e56e5d873457238).

- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L102670)

  Set the `xml:lang` attribute of a node.

  **Результат:** 0 on success, 1 if arguments are invalid, -1 if a
  memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetLang(cur := input_cur; lang := input_lang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4733) · [tree.h:1280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4874c81071585da8).

- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L102681)

  Set (or reset) the name of a node.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetName(cur := input_cur; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4867) · [tree.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8aa0507e42beaf94).

- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L102761)

  Set the `xml:space` attribute of a node.

  **Результат:** 0 on success, 1 if arguments are invalid, -1 if a
  memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetSpacePreserve(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4793) · [tree.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_983d8bc87ba74f8c).

- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L96798)

  **Результат:** a copy of path.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNormalizeWindowsPath(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L613) · [xmlIO.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0931b0b4a8b8168).

- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L106860)

  Removing content.

  **Результат:** 0 on success or -1 if the attribute was not found or
  arguments are invalid.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRemoveProp(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1702) · [tree.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5887a685a9d9afe4).

- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L101633)

  Namespaces.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSearchNs(doc := input_doc; node := input_node; nameSpace := input_nameSpace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1175) · [tree.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d30f49e006b02e6).

- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L101619)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSearchNsByHref(doc := input_doc; node := input_node; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b55b33478962373).

- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L97279)

  Handling Buffers, the old ones see `xmlBuf` for the new ones.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetBufferAllocationScheme(scheme := input_scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1490) · [tree.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1823b9ed6107343a).

- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L102905)

  Set the namespace of an element or attribute node. Passing a NULL namespace unsets the namespace.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetNs(node := input_node; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L572) · [tree.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7edda7f0eedad58).

- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L102949)

  Set (or reset) an element's attribute.

  **Результат:** the attribute pointer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetNsProp(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6544) · [tree.h:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_255eeb24fa1a7c95).

- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L102635)

  Changing the content.

  **Результат:** the attribute pointer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetProp(node := input_node; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6505) · [tree.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfed8d67ea5aea2a).

- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L98681)

  Parse an XML qualified name.

  **Результат:** NULL if the name doesn't have a prefix. Otherwise, returns the
  local part, and prefix is updated to get the Prefix. Both the return value
  and the prefix must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSplitQName2(name := input_name; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L202) · [tree.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eac9586dfbb34768).

- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L98666)

  Parse an XML qualified name.

  **Результат:** NULL if it is not a Qualified Name, otherwise, update len
  with the length in byte of the prefix and return a pointer
  to the start of the name without the prefix

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSplitQName3(name := input_name; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L257) · [tree.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c75fcd53c857967b).

- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L102747)

  Concat the given string at the end of the existing node content.

  **Результат:** -1 in case of error, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextConcat(node := input_node; content := input_content; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6652) · [tree.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a324026620d48ad4).

- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L107559)

  Merge the second text node into the first. If `first` is NULL, `second` is returned. Otherwise, the second node is unlinked and freed.

  **Результат:** the first text node augmented or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextMerge(first := input_first; second := input_second)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5472) · [tree.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2da667415b690500).

- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L102921)

  Remove an attribute of an element.

  **Результат:** 0 if successful, -1 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnsetNsProp(node := input_node; ns := input_ns; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6484) · [tree.h:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1302)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6345106a7104f26b).

- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L102707)

  Remove an attribute of an element. This handles only attributes in no namespace.

  **Результат:** 0 if successful, -1 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnsetProp(node := input_node; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6464) · [tree.h:1306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_125e676b0fff5e90).

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L96148)

  empty XML element

  **Результат:** the string that was stored in the XML element

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_empty_elem(p := input_p; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L298) · [apr_xml.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e46d889bb6962659).

- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L106960)

  Return a pointer to the end of the buffer content.

  **Результат:** the end of the internal content or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufEnd(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L370) · [tree.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37fe281ae9d9b916).

- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L100372)

  Discard bytes at the start of a buffer.

  **Результат:** the number of bytes removed or 0 in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufShrink(buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L231) · [tree.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9fe41b7e9098ea75).

- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L106971)

  Return the size of the buffer content.

  **Результат:** size of buffer content in bytes

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufUse(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L406) · [tree.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac33e5f686318138).

- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L100461)

  Append bytes to a buffer.

  **Результат:** an xmlParserErrors code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferAdd(buf := input_buf; str := input_str; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L984) · [tree.h:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3fce3b12059354f7).

- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L100470)

  Prepend bytes to a buffer.

  **Результат:** an xmlParserErrors code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferAddHead(buf := input_buf; str := input_str; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1015) · [tree.h:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7caff9283cb21a3f).

- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L100386)

  Append a zero-terminated C string to a buffer.

  **Результат:** an xmlParserErrors code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCCat(buf := input_buf; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1082) · [tree.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fdd9f8997ebce483).

- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L100427)

  Append a zero-terminated string to a buffer.

  **Результат:** an xmlParserErrors code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCat(buf := input_buf; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1070) · [tree.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7cf899629239825b).

- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L106500)

  Create a buffer.

  **Результат:** the new structure.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [buf.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L646) · [tree.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5ec3676a55289b06).

- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L109116)

  Create a buffer with an initial size.

  **Результат:** the new structure.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreateSize(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L675) · [tree.h:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1504)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_35caf0a3dea541df).

- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L99793)

  Create a static buffer.

  **Результат:** a new buffer

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreateStatic(mem := input_mem; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L746) · [tree.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_798ecfcbac03192f).

- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L106983)

  Extract buffer content.

  **Результат:** the buffer content

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferDetach(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L712) · [tree.h:1544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1544)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d3082f9daf68cf8).

- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L106992)

  Empty a buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferEmpty(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L802) · [tree.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f94a80a391745223).

- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L106998)

  Free a buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferFree(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L784) · [tree.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77e0e4a8d590a5da).

- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L100674)

  Grow a buffer.

  **Результат:** the new available space or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferGrow(buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L855) · [tree.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ca9a772d45800c93).

- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L96630)

  Get the size of the buffer content.

  **Результат:** the size of the buffer content in bytes

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferLength(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L946) · [tree.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8bb7fb377a45fe1).

- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L100695)

  Resize a buffer to a minimum size.

  **Результат:** 1 on succes, 0 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferResize(buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L961) · [tree.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c4d4505d4304f7ab).

- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L100682)

  Discard bytes at the start of a buffer.

  **Результат:** the number of bytes removed, or -1 in case of failure.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferShrink(buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L825) · [tree.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8100bc4227b5dd4f).

- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L100438)

  Append a zero-terminated `xmlChar` string to a buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteCHAR(buf := input_buf; string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1094) · [tree.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df1ac4c71d490c73).

- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L100397)

  Append a zero-terminated C string to a buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteChar(buf := input_buf; string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1105) · [tree.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af2df7785542db3f).

- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L100445)

  Append a quoted string to a buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteQuotedString(buf := input_buf; string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buf.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1118) · [tree.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d0d91c021e0d75).

- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L107648)

  5 interfaces from DOM ElementTraversal, but different in entities traversal.

  **Результат:** the number of element children or 0 if arguments are
  invalid.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlChildElementCount(parent := input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3152) · [tree.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f945f92604669908).

- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L101237)

  Creating/freeing new structures.

  **Результат:** a pointer to the new or existing DTD object or NULL if
  arguments are invalid or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateIntSubset(doc := input_doc; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L705) · [tree.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e9995ed59ef22fc).

- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L99950)

  ************************************************************* * Checking routines * * **************************************************************

  **Результат:** the number of errors found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugCheckDocument(output := input_output; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [debugXML.c:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1500) · [debugXML.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b97a4c3b8556d9d3).

- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97348)

  Registers a callback for node destruction

  **Результат:** the previous value of the deregistration function

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDeregisterNodeDefault(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:8891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8891) · [tree.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d30e1ca0408e3caf).

- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L102874)

  Copy a node into another document.

  **Результат:** the copied node or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocCopyNode(node := input_node; doc := input_doc; recursive := input_recursive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4153) · [tree.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa3a17c9bbc8fd1).

- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L101498)

  Copy a node list and all children into a new document.

  **Результат:** the head of the copied list or NULL if a memory
  allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocCopyNodeList(doc := input_doc; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4177) · [tree.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_46d8362b7bc42e26).

- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L97158)

  Get the root element of the document.

  **Результат:** the root element or NULL if no element was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocGetRootElement(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4663) · [tree.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efcca4a5c796efa5).

- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L101512)

  Changing the structure.

  **Результат:** the unlinked old root element or NULL if the document
  didn't have a root element or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocSetRootElement(doc := input_doc; root := input_root)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4687) · [tree.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edb4b4a158c953f3).

- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L107608)

  Find the first child node which is an element.

  **Результат:** the first element or NULL if parent has no children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFirstElementChild(parent := input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3187) · [tree.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a85d53356e05ce59).

- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L106266)

  Get the global compression level, ZLIB based.

  **Результат:** 0 (uncompressed) to 9 (max compression)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetCompressMode()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tree.c:6705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6705) · [tree.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d3b4bb3fcec33fc7).

- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L97136)

  Compression.

  **Результат:** 0 (uncompressed) to 9 (max compression)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDocCompressMode(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6677) · [tree.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de56f59d945a0b40).

- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L97147)

  Get the internal subset of a document.

  **Результат:** a pointer to the DTD object or NULL if not found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetIntSubset(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L684) · [tree.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7abab45e48a83dc3).

- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L97241)

  Find the last child of a node.

  **Результат:** the last child or NULL if parent has no children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetLastChild(parent := input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3134) · [tree.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc5622246e128726).

- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L97201)

  Navigating.

  **Результат:** the line number if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetLineNo(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4436) · [tree.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ac751e8234a0dff).

- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L97212)

  Checks whether this node is an empty or whitespace-only text node.

  **Результат:** 1 if yes, 0 if no

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsBlankNode(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6627) · [tree.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7359481f57609280).

- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L97014)

  XHTML

  **Результат:** 1 if true, 0 if not and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsXHTML(systemID := input_systemID; publicID := input_publicID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:8843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8843) · [tree.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce1d550483d97bfb).

- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L107615)

  Find the last child node which is an element.

  **Результат:** the last element or NULL if parent has no children.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLastElementChild(parent := input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3220) · [tree.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1473)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fcd0b9f31fb59b31).

- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L107338)

  Link operators

  **Результат:** a pointer to the data referenced from this link

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLinkGetData(lk := input_lk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L538) · [list.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25ba63f15b6abe4b).

- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L102488)

  Insert data in the ordered list at the end for this value

  **Результат:** 0 in case of success, 1 in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListAppend(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L271) · [list.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9c1511116b8a62a).

- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L107408)

  Remove the all data in the list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListClear(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L378) · [list.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e517b3bfd524ba4b).

- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L107352)

  Move all the element from the old list in the new list

  **Результат:** 0 in case of success 1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListCopy(cur := input_cur; old := input_old)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L686) · [list.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2915a8b2e0be1ae).

- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L99158)

  Creation/Deletion

  **Результат:** the new list or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListCreate(deallocator := input_deallocator; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L167) · [list.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1cdb64d6e074ee3).

- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L107414)

  Deletes the list and its associated data

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListDelete(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L297) · [list.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ddf02709b68228b).

- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L107449)

  Duplicate the list

  **Результат:** a new copy of the list or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListDup(old := input_old)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L659) · [list.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b05e23c503bb82f7).

- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L107374)

  Is the list empty ?

  **Результат:** 1 if the list is empty, 0 if not empty and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListEmpty(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L399) · [list.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a928c05878d4772).

- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L107392)

  Get the last element in the list

  **Результат:** the last element in the list, or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListEnd(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L427) · [list.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44f8253e70013515).

- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L107399)

  Get the first element in the list

  **Результат:** the first element in the list, or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListFront(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L413) · [list.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8a2bca09bc70f6f).

- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L107363)

  include all the elements of the second list in the first one and clear the second list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListMerge(l1 := input_l1; l2 := input_l2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L645) · [list.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa0c8dcd62ab022b).

- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L107420)

  Removes the last element in the list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPopBack(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L472) · [list.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bb4819c59764b94).

- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L107426)

  Removes the first element in the list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPopFront(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L460) · [list.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d151ff89bdc870e).

- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L102504)

  add the new data at the end of the list

  **Результат:** 1 if successful, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPushBack(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L511) · [list.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d66b6b366bd8ac57).

- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L102512)

  add the new data at the beginning of the list

  **Результат:** 1 if successful, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPushFront(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L484) · [list.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_53fe4fdaf0d80857).

- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L102520)

  Remove the all instance associated to data in the list

  **Результат:** the number of deallocation, or 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveAll(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L358) · [list.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9964e6832b790735).

- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L102528)

  Remove the first instance associated to data in the list

  **Результат:** 1 if a deallocation occurred, or 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveFirst(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L312) · [list.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07fa8117a66ff0ef).

- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L102536)

  Remove the last instance associated to data in the list

  **Результат:** 1 if a deallocation occurred, or 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveLast(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L335) · [list.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aff2217952b0ae4e).

- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L107432)

  Advanced Operators

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverse(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L552) · [list.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3d0263c692fface).

- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L102549)

  Search the list in reverse order for an existing value of `data`

  **Результат:** the value associated to `data` or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverseSearch(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L224) · [list.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_84c5fd96decfcd75).

- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L102466)

  Walk all the element of the list in reverse order and apply the walker function to it

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverseWalk(l := input_l; walker := input_walker; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L625) · [list.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bebdd7bae9e56a3d).

- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L102557)

  Basic Operators

  **Результат:** the value associated to `data` or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSearch(l := input_l; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L205) · [list.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e62dc7e33ef2e39).

- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L107381)

  Get the number of elements in the list

  **Результат:** the number of elements in the list or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSize(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L441) · [list.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e298523fd350acf0).

- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L107438)

  Sort all the elements in the list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSort(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L576) · [list.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5071cd40d29234a).

- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L102474)

  Walk all the element of the first from first to last and apply the walker function to it

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListWalk(l := input_l; walker := input_walker; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [list.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L605) · [list.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f889536a71a16cb6).

- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L107577)

  Find the closest following sibling which is a element.

  **Результат:** the sibling or NULL if no sibling was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNextElementSibling(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3287) · [tree.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11d076afb9fd2934).

- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L98952)

  Look up the value of an element's attribute.

  **Результат:** 0 on success, 1 if no attribute was found, -1 if a
  memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetAttrValue(node := input_node; name := input_name; nsUri := input_nsUri; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6336) · [tree.h:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58a3c5d2c8e46b7b).

- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L98838)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeListGetRawString(doc := input_doc; list := input_list; inLine := input_inLine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1b99f6d78876c52c).

- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L101310)

  Serializes attribute children (text and entity reference nodes) into a string.

  **Результат:** a string or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeListGetString(doc := input_doc; list := input_list; inLine := input_inLine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1355) · [tree.h:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2c0f8e199313aa7).

- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L107584)

  Find the closest preceding sibling which is a element.

  **Результат:** the sibling or NULL if no sibling was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPreviousElementSibling(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:3253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3253) · [tree.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05f5caae212c3efe).

- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97435)

  Registers a callback for node creation

  **Результат:** the old value of the registration function

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterNodeDefault(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:8873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8873) · [tree.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c320ab06c29508f).

- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L97498)

  Set the global compression level, ZLIB based.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetCompressMode(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6718) · [tree.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_758a2676e851b5fe).

- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L101362)

  Set the compression level of a document, ZLIB based.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetDocCompressMode(doc := input_doc; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:6689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6689) · [tree.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1420)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c5b10f7c878c64a).

- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97355)

  Set per-thread default value.

  **Результат:** the old value

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefDeregisterNodeDefault(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [globals.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1084) · [tree.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_902b576e1bd8f084).

- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97442)

  Set per-thread default value.

  **Результат:** the old value

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefRegisterNodeDefault(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [globals.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1061) · [tree.h:1485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1485)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d236397b0d879e62).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
