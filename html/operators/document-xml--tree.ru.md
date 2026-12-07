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

  Скопируйте документ. Если рекурсивно, дерево содержимого также будет скопировано, а также DTD, namespace и объекты.

  **Результат:** скопированный документ или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyDoc(doc := input_doc; recursive := input_recursive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4308) · [tree.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_362d2ee17578207c).

- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L107693)

  Скопируйте namespace.

  **Результат:** скопированное namespace или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNamespace(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3608) · [tree.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b007b1501d98a2a).

- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L107700)

  Скопируйте список namespace.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNamespaceList(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3630) · [tree.h:1200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a687f9584769418f).

- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L102774)

  Скопируйте узел.

  **Результат:** скопированный узел или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNode(node := input_node; recursive := input_recursive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4128) · [tree.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6b30f8cf82abf26).

- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L107570)

  Скопируйте список узлов и всех дочерних узлов.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNodeList(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4190) · [tree.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbfff7a2776f7d24).

- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L102820)

  Создайте копию атрибута. Эта function устанавливает родительский pointer копии на `target`, но не устанавливает атрибут целевого элемента. Пользователям следует рассмотреть возможность установки атрибута путем последующего вызова #xmlAddChild или сброса родительского pointer на NULL.

  **Результат:** скопированный атрибут или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyProp(target := input_target; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3779) · [tree.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1a3aab78f856a88).

- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L102829)

  Создайте копию списка атрибутов. Эта function устанавливает родительские pointer скопированных атрибутов на `target`, но не устанавливает атрибуты в целевом элементе.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyPropList(target := input_target; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3796) · [tree.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_decbb92826787090).

- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L107131)

  Освободите документ, включая все дочерние элементы и связанные DTD.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeDoc(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L917) · [tree.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58eee0b058b54235).

- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L107533)

  Освободите узел, включая всех дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNode(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3409) · [tree.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf6bdbf4393c2e37).

- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L107539)

  Освободите список узлов, включая всех дочерних узлов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNodeList(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3322) · [tree.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_210620a1046dbd97).

- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L107709)

  Освободите object xmlNs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNs(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L589) · [tree.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa34eab07bf93660).

- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L107715)

  Освободите список object xmlNs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNsList(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L604) · [tree.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_810a66e05e377a6c).

- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L106869)

  Освободите атрибут, включая всех дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeProp(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1678) · [tree.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7c60e24626d7b66a).

- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L106875)

  Освободите список атрибутов, включая всех дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreePropList(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1662) · [tree.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc5fa3e0cde695c5).

- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L101163)

  Создайте узел раздела CDATA.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCDataBlock(doc := input_doc; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2370) · [tree.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_643fd01d692fad97).

- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L101147)

  Создайте пустой узел ссылки на объект.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCharRef(doc := input_doc; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2159) · [tree.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6910af5cb1030580).

- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L102966)

  Создайте новый дочерний элемент и добавьте его к родительскому элементу.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewChild(parent := input_parent; ns := input_ns; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2654) · [tree.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_233de1a197a957ff).

- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L96691)

  Использование этой function — DISCOURAGED в пользу #xmlNewDocComment.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewComment(content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2332) · [tree.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4f77305ad0a6b04).

- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L97124)

  Создает новый документ XML. Если используется версия NULL, `"1.0"` .

  **Результат:** новый документ или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDoc(version := input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L873) · [tree.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_612297b875ffd79a).

- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L101086)

  Создайте узел комментариев.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocComment(doc := input_doc; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2406) · [tree.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfc52e4f8a7ce335).

- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L107153)

  Создайте узел фрагмента документа.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocFragment(doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2000) · [tree.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_945ac14c1292e53b).

- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L101735)

  Создание новых узлов.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocNode(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1874) · [tree.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1030)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_117267ba699ea44c).

- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L101763)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocNodeEatName(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1928) · [tree.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_623c92447acb685b).

- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L101263)

  Создайте object инструкции обработки.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocPI(doc := input_doc; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1743) · [tree.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa7c61aad075ca7d).

- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L101278)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocProp(doc := input_doc; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1606) · [tree.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L998)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8368aa78900eeb54).

- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L101745)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocRawNode(doc := input_doc; ns := input_ns; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1963) · [tree.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_026fec5d18c4ade0).

- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L98724)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocText(doc := input_doc; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2260) · [tree.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3e60398fafe5fec).

- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L101172)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocTextLen(doc := input_doc; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2314) · [tree.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4806befefb8d720c).

- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L103008)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNode(ns := input_ns; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1806) · [tree.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de4d722575bfbf6d).

- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L103022)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNodeEatName(ns := input_ns; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1821) · [tree.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_81da2fd7c7441b17).

- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L102611)

  Создайте новое namespace. Для namespace по умолчанию `prefix` должно быть NULL. namespace URI в `href` не проверяется. Вы должны обязательно передать действительный URI.

  **Результат:** новый pointer namespace или NULL, если argument недопустимы, префикс уже используется или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNs(node := input_node; href := input_href; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L500) · [tree.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_85ce1f72e8fc56ca).

- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L102939)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNsProp(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1554) · [tree.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ae9c86d7615a1b5).

- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L102994)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewNsPropEatName(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1581) · [tree.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1a6ab7d1dfb54753).

- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L96766)

  Создайте узел инструкций обработки.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewPI(name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1791) · [tree.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1064)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fbca59987603ebe6).

- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L102626)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewProp(node := input_node; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1529) · [tree.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e591237b2c542fda).

- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L98761)

  Создайте новый узел ссылки на объект, связав результат с объектом в `doc`, если он найден.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewReference(doc := input_doc; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2197) · [tree.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7e8d4021d11e9c26).

- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L96698)

  Создайте текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewText(content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2027) · [tree.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7aa8315f405f0aaa).

- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L102976)

  Создайте новый дочерний элемент и добавьте его к родительскому элементу.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextChild(parent := input_parent; ns := input_ns; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2065) · [tree.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4896354661031693).

- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L98478)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextLen(content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2277) · [tree.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ca2a367d122b4fb).

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L107629)

  Отсоедините `cur` и добавьте его к дочерним элементам `parent`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddChild(parent := input_parent; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3052) · [tree.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e810c89c2d8f8eed).

- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L107637)

  Добавьте список узлов к другому узлу.

  **Результат:** последний дочерний элемент или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddChildList(parent := input_parent; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2977) · [tree.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a3b623e67a4d18fe).

- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L107506)

  Отключает `cur` и вставляет его как следующего родственного элемента после `prev`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddNextSibling(cur := input_cur; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2876) · [tree.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d022b4a751bace1).

- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L107515)

  Отключает `cur` и вставляет его как предыдущий одноуровневый элемент перед `next`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddPrevSibling(cur := input_cur; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2905) · [tree.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8a7fc318d1ffc2d3).

- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L107524)

  Отключает `cur` и вставляет его как последний родственный элемент `node`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddSibling(cur := input_cur; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2934) · [tree.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_82ef6d6387bca684).

- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L100939)

  Исправьте namespace перед перемещением узла.

  **Результат:** 0, если операция прошла успешно, 1, если указан узел неподдерживаемого type, 2, если указан узел еще не поддерживаемого type, и -1, если указан API/внутренние ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapAdoptNode(ctxt := input_ctxt; sourceDoc := input_sourceDoc; node := input_node; destDoc := input_destDoc; destParent := input_destParent; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:8731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8731) · [tree.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f431d60a2e69a6d4).

- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L100963)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapCloneNode(ctxt := input_ctxt; sourceDoc := input_sourceDoc; node := input_node; clonedNode := input_clonedNode; destDoc := input_destDoc; destParent := input_destParent; deep := input_deep; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a45bf50ceda98da).

- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L100977)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapReconcileNamespaces(ctxt := input_ctxt; elem := input_elem; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf53da052fbdc93f).

- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L100916)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapRemoveNode(ctxt := input_ctxt; doc := input_doc; node := input_node; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2d270488828b092c).

- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L101525)

  Обработка namespace.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReconciliateNs(doc := input_doc; tree := input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5989) · [tree.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_154a0b6a8da96057).

- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L107597)

  Отсоедините старый узел. Если указан `cur`, он отсоединяется и вставляется вместо `old`.

  **Результат:** `old` или NULL, если argument недопустимы или при memory allocation произошел сбой.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReplaceNode(old := input_old; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3542) · [tree.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e14a8dc91065243).

- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L102844)

  Свяжите все поддеревья в `list` с новым документом.

  **Результат:** 0 об успехе. Если при memory allocation произошел сбой, возвращается -1.
  В случае сбоя все поддеревья будут обновлены, но некоторые string могут быть потеряны.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetListDoc(list := input_list; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2623) · [tree.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33d3de11931247e3).

- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L102858)

  Свяжите все узлы дерева с новым документом.

  **Результат:** 0 об успехе. Если при memory allocation произошел сбой, возвращается -1.
  В случае сбоя будет обновлено все дерево, но некоторые string могут быть потеряны.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetTreeDoc(tree := input_tree; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:2569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L2569) · [tree.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e58a70a53e13e6f5).

- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L107545)

  Отсоединить узел от его дерева.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnlinkNode(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3509) · [tree.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7632ec53cad426f).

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

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10b95cb24a3d620a).

- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L96607)

  Несколько общедоступных процедур для xmlBuf. Поскольку предполагается, что они будут использоваться в основном внутри компании, большая часть процедур находится внутри buf.h.

  **Результат:** внутреннее содержимое или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufContent(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L355) · [tree.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4a27e3ad0e5b2275).

- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L100338)

  Добавьте строковое значение узла к `buf`. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufGetNodeContent(buf := input_buf; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5191) · [tree.h:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_38c358ab9c666103).

- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L96619)

  Получить pointer на содержимое buffer.

  **Результат:** внутреннее содержание

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferContent(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L931) · [tree.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c9c1519b020cc15a).

- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L100496)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferSetAllocationScheme(buf := input_buf; scheme := input_scheme)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06d777ba0c1ebf75).

- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L98359)

  Создайте QName из префикса и локального имени.

  **Результат:** новая string, которая должна быть освобождена вызывающей стороной, если она отличается от `memory` и `ncname` или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildQName(ncname := input_ncname; prefix := input_prefix; memory := input_memory; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L154) · [tree.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L957)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_31a3ba2f5777c1fb).

- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L106401)

  Получите схему распределения buffer.

  **Результат:** текущая схема распределения

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetBufferAllocationScheme()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [buf.c:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L634) · [tree.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1ad5f505f91d61f).

- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L98926)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNoNsProp(node := input_node; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6403) · [tree.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f13a976b1f496095).

- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L97230)

  Создайте путь на основе structure для данного узла.

  **Результат:** новый путь или NULL в случае ошибки. Вызывающий должен освободить возвращаемую string

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNodePath(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4450) · [tree.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_20fe6e352dc588d8).

- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L98710)

  Найдите все namespace узла в scope.

  **Результат:** завершающийся array pointer namespace NULL, который должен быть освобожден вызывающим объектом, или NULL, если namespace не найдены или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsList(doc := input_doc; node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5578) · [tree.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a080036cde7666a3).

- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L98824)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsListSafe(doc := input_doc; node := input_node; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2b41c5357b82bf4).

- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L98898)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetNsProp(node := input_node; name := input_name; nameSpace := input_nameSpace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6433) · [tree.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8281eaee4990e73).

- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L98934)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetProp(node := input_node; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6373) · [tree.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eda37b504d2f9dd3).

- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L98883)

  Поиск атрибута элемента.

  **Результат:** атрибут или объявление атрибута или NULL, если ни один из них не найден. Также возвращает NULL, если при memory allocation произошел сбой, что сделало эту function ненадежной.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHasNsProp(node := input_node; name := input_name; nameSpace := input_nameSpace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6314) · [tree.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b21980932d1a9fcd).

- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L98913)

  Поиск атрибута элемента.

  **Результат:** атрибут или объявление атрибута или NULL, если ни один из них не найден. Также возвращает NULL, если memory allocation не удалось, что делает эту function ненадежной.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHasProp(node := input_node; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6264) · [tree.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3af0b5befaa7e28a).

- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L102496)

  Вставьте данные в упорядоченный список в начале для этого значения.

  **Результат:** 0 в случае успеха, 1 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListInsert(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L243) · [list.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8bdb11ba485aaa1c).

- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L102649)

  Добавьте дополнительную подстроку к содержимому узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeAddContent(cur := input_cur; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5454) · [tree.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc0583d9d7c5b24a).

- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L102723)

  Добавьте дополнительную подстроку к содержимому узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeAddContentLen(cur := input_cur; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5404) · [tree.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c1a29d6c5171b1e0).

- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L100485)

  Добавьте строковое значение узла к `buffer`. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeBufGetContent(buffer := input_buffer; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5098) · [tree.h:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e27155650db86d27).

- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L98696)

  См. #xmlNodeGetBaseSafe. Эта function не позволяет отличить ошибки memory allocation от несуществующей базы.

  **Результат:** pointer на базу URL или NULL, если не найден. Вызывающий объект должен освободить memory с помощью #xmlFree.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetBase(doc := input_doc; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5081) · [tree.h:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68bf15bda58e9a97).

- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L98810)

  Ищет базу URI. Код должен работать как с документами XML, так и с HTML, даже если базовые механизмы совершенно разные. Он возвращает базу, определенную в разделах RFC 2396  "5.1.1. Base URI within Document Content" и "5.1.2. Base URI from the Encapsulating Entity". Однако он не возвращает базу документов (в данном случае 5.1.3),  используйте `doc->URL`.

  **Результат:** 0 в случае успеха, 1, если URI или argument недействителен, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetBaseSafe(doc := input_doc; cur := input_cur; baseOut := input_baseOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4965) · [tree.h:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ddc52ad64555798).

- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L97182)

  Возвращает строковое значение узла. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** новая string или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetContent(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5243) · [tree.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_207febc115002191).

- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L97190)

  Найдите `xml:lang` узла.

  **Результат:** pointer на значение языка или NULL, если он не найден. Вызывающий объект должен освободить memory с помощью #xmlFree.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetLang(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4760) · [tree.h:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9652c9315852e7e5).

- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L97170)

  Найдите `xml:space` узла.

  **Результат:** -1, если xml:space не наследуется, 0, если "default", 1 , если "preserve"

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetSpacePreserve(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4827) · [tree.h:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b0e69b27be3bec73).

- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L97219)

  Проверьте, является ли узел текстовым узлом.

  **Результат:** 1, если да, 0, если нет.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeIsText(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6613) · [tree.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d34cc029fb98d2ef).

- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L102694)

  Установите (или сбросьте) базовый URI узла, т.е. значение атрибута `xml:base`.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetBase(cur := input_cur; uri := input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4912) · [tree.h:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c788e92078ff3b15).

- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L102657)

  Замените текстовое содержимое узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetContent(cur := input_cur; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5365) · [tree.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24e421ca2ac13082).

- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L102732)

  См. #xmlNodeSetContent.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetContentLen(cur := input_cur; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5391) · [tree.h:1255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e56e5d873457238).

- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L102670)

  Установите атрибут `xml:lang` узла.

  **Результат:** 0 в случае успеха, 1, если argument недействительны, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetLang(cur := input_cur; lang := input_lang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4733) · [tree.h:1280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4874c81071585da8).

- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L102681)

  Установите (или сбросьте) имя узла.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetName(cur := input_cur; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4867) · [tree.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8aa0507e42beaf94).

- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L102761)

  Установите атрибут `xml:space` узла.

  **Результат:** 0 в случае успеха, 1, если argument недействительны, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeSetSpacePreserve(cur := input_cur; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4793) · [tree.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_983d8bc87ba74f8c).

- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L96798)

  **Результат:** копия пути.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNormalizeWindowsPath(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L613) · [xmlIO.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0931b0b4a8b8168).

- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L106860)

  Удаление контента.

  **Результат:** 0 в случае успеха или -1, если атрибут не найден или argument недействительны.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRemoveProp(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1702) · [tree.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5887a685a9d9afe4).

- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L101633)

  namespace.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSearchNs(doc := input_doc; node := input_node; nameSpace := input_nameSpace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1175) · [tree.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d30f49e006b02e6).

- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L101619)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSearchNsByHref(doc := input_doc; node := input_node; href := input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b55b33478962373).

- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L97279)

  Обрабатывая buffer, старые видят `xmlBuf` для новых.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetBufferAllocationScheme(scheme := input_scheme)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1490) · [tree.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1823b9ed6107343a).

- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L102905)

  Установите namespace элемента или узла атрибута. Передача namespace NULL сбрасывает namespace.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetNs(node := input_node; ns := input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L572) · [tree.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7edda7f0eedad58).

- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L102949)

  Установите (или сбросьте) атрибут элемента.

  **Результат:** pointer атрибута.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetNsProp(node := input_node; ns := input_ns; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6544) · [tree.h:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_255eeb24fa1a7c95).

- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L102635)

  Изменение контента.

  **Результат:** pointer атрибута.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetProp(node := input_node; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6505) · [tree.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfed8d67ea5aea2a).

- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L98681)

  Разберите полное имя XML.

  **Результат:** NULL, если имя не имеет префикса. В противном случае возвращается локальная часть, а префикс обновляется для получения префикса. И return value, и префикс должны быть освобождены вызывающей стороной.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSplitQName2(name := input_name; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L202) · [tree.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eac9586dfbb34768).

- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L98666)

  Разберите полное имя XML.

  **Результат:** NULL, если это не полное имя, в противном случае обновите len, указав длину префикса в byte, и верните pointer на начало имени без префикса.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSplitQName3(name := input_name; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L257) · [tree.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c75fcd53c857967b).

- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L102747)

  Соедините данную string в конце существующего содержимого узла.

  **Результат:** -1 в случае ошибки, 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextConcat(node := input_node; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6652) · [tree.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a324026620d48ad4).

- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L107559)

  Объедините второй текстовый узел с первым. Если `first` — это NULL, `second` , возвращается. В противном случае второй узел отключается и освобождается.

  **Результат:** первый текстовый узел дополнен или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextMerge(first := input_first; second := input_second)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L5472) · [tree.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2da667415b690500).

- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L102921)

  Удалить атрибут элемента.

  **Результат:** 0 в случае успеха, -1, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnsetNsProp(node := input_node; ns := input_ns; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6484) · [tree.h:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1302)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6345106a7104f26b).

- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L102707)

  Удалить атрибут элемента. Это обрабатывает только атрибуты без namespace.

  **Результат:** 0 в случае успеха, -1, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnsetProp(node := input_node; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6464) · [tree.h:1306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_125e676b0fff5e90).

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L96148)

  пустой элемент XML

  **Результат:** string, которая хранилась в элементе XML

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_empty_elem(p := input_p; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L298) · [apr_xml.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e46d889bb6962659).

- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L106960)

  Возвращает pointer на конец содержимого buffer.

  **Результат:** конец внутреннего содержимого или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufEnd(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L370) · [tree.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37fe281ae9d9b916).

- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L100372)

  Отбросить byte в начале buffer.

  **Результат:** количество удаленных byte или 0 в случае сбоя

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufShrink(buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L231) · [tree.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9fe41b7e9098ea75).

- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L106971)

  Возвращает размер содержимого buffer.

  **Результат:** размер содержимого buffer в byte

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufUse(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L406) · [tree.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac33e5f686318138).

- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L100461)

  Добавить byte в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferAdd(buf := input_buf; str := input_str; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L984) · [tree.h:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3fce3b12059354f7).

- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L100470)

  Добавлять byte в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferAddHead(buf := input_buf; str := input_str; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1015) · [tree.h:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7caff9283cb21a3f).

- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L100386)

  Добавьте string C с нулевым завершением в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCCat(buf := input_buf; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1082) · [tree.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fdd9f8997ebce483).

- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L100427)

  Добавить string с нулевым завершением в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCat(buf := input_buf; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1070) · [tree.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7cf899629239825b).

- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L106500)

  Создайте buffer.

  **Результат:** новая structure.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [buf.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L646) · [tree.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5ec3676a55289b06).

- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L109116)

  Создайте buffer с начальным размером.

  **Результат:** новая structure.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreateSize(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L675) · [tree.h:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1504)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_35caf0a3dea541df).

- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L99793)

  Создайте статический buffer.

  **Результат:** новый buffer

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferCreateStatic(mem := input_mem; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L746) · [tree.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_798ecfcbac03192f).

- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L106983)

  Извлечь содержимое buffer.

  **Результат:** содержимое buffer

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferDetach(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L712) · [tree.h:1544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1544)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d3082f9daf68cf8).

- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L106992)

  Очистить buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferEmpty(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L802) · [tree.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f94a80a391745223).

- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L106998)

  Освободите buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferFree(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L784) · [tree.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77e0e4a8d590a5da).

- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L100674)

  Вырастить buffer.

  **Результат:** новое доступное пространство или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferGrow(buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L855) · [tree.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ca9a772d45800c93).

- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L96630)

  Получите размер содержимого buffer.

  **Результат:** размер содержимого buffer в byte

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferLength(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L946) · [tree.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8bb7fb377a45fe1).

- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L100695)

  Измените размер buffer до минимального размера.

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferResize(buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L961) · [tree.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c4d4505d4304f7ab).

- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L100682)

  Отбросить byte в начале buffer.

  **Результат:** количество удаленных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferShrink(buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L825) · [tree.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8100bc4227b5dd4f).

- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L100438)

  Добавьте в buffer string `xmlChar` с нулевым завершением.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteCHAR(buf := input_buf; string := input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1094) · [tree.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df1ac4c71d490c73).

- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L100397)

  Добавьте string C с нулевым завершением в buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteChar(buf := input_buf; string := input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1105) · [tree.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af2df7785542db3f).

- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L100445)

  Добавить string в кавычках в buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferWriteQuotedString(buf := input_buf; string := input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L1118) · [tree.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33d0d91c021e0d75).

- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L107648)

  Интерфейсы 5 от DOM ElementTraversal, но отличаются обходом сущностей.

  **Результат:** количество дочерних элементов или 0, если argument недопустимы.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlChildElementCount(parent := input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3152) · [tree.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f945f92604669908).

- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L101237)

  Создание/освобождение новых structure.

  **Результат:** pointer на новый или существующий object DTD или NULL, если argument недопустимы или memory allocation завершилось неудачно.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateIntSubset(doc := input_doc; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L705) · [tree.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e9995ed59ef22fc).

- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L99950)

  ********************************************************** * Проверка процедур * * *************************************************************

  **Результат:** количество найденных ошибок

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugCheckDocument(output := input_output; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1500) · [debugXML.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b97a4c3b8556d9d3).

- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97348)

  Регистрирует callback для уничтожения узла

  **Результат:** предыдущее значение function отмены регистрации

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDeregisterNodeDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:8891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8891) · [tree.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d30e1ca0408e3caf).

- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L102874)

  Скопируйте узел в другой документ.

  **Результат:** скопированный узел или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocCopyNode(node := input_node; doc := input_doc; recursive := input_recursive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4153) · [tree.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa3a17c9bbc8fd1).

- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L101498)

  Скопируйте список узлов и всех дочерних узлов в новый документ.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocCopyNodeList(doc := input_doc; node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4177) · [tree.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46d8362b7bc42e26).

- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L97158)

  Получите корневой элемент документа.

  **Результат:** корневой элемент или NULL, если элемент не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocGetRootElement(doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4663) · [tree.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efcca4a5c796efa5).

- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L101512)

  Изменение structure.

  **Результат:** несвязанный старый корневой элемент или NULL, если в документе не было корневого элемента или не удалось выделить memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocSetRootElement(doc := input_doc; root := input_root)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4687) · [tree.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edb4b4a158c953f3).

- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L107608)

  Найдите первый дочерний узел, который является элементом.

  **Результат:** первый элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFirstElementChild(parent := input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3187) · [tree.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a85d53356e05ce59).

- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L106266)

  Получите глобальный уровень сжатия на основе ZLIB.

  **Результат:** От 0 (без сжатия) до 9 (максимальное сжатие)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetCompressMode()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tree.c:6705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6705) · [tree.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d3b4bb3fcec33fc7).

- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L97136)

  Сжатие.

  **Результат:** От 0 (без сжатия) до 9 (максимальное сжатие)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDocCompressMode(doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6677) · [tree.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de56f59d945a0b40).

- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L97147)

  Получить внутреннюю часть документа.

  **Результат:** pointer на object DTD или NULL, если он не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetIntSubset(doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L684) · [tree.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7abab45e48a83dc3).

- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L97241)

  Найдите последнего дочернего элемента узла.

  **Результат:** последний дочерний элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetLastChild(parent := input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3134) · [tree.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc5622246e128726).

- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L97201)

  Навигация.

  **Результат:** номер строки в случае успеха, -1 в противном случае

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetLineNo(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4436) · [tree.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ac751e8234a0dff).

- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L97212)

  Проверяет, является ли этот узел пустым или текстовым узлом, содержащим только пробелы.

  **Результат:** 1, если да, 0, если нет.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsBlankNode(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6627) · [tree.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7359481f57609280).

- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L97014)

  XHTML

  **Результат:** 1, если истинно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsXHTML(systemID := input_systemID; publicID := input_publicID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:8843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8843) · [tree.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ce1d550483d97bfb).

- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L107615)

  Найдите последний дочерний узел, который является элементом.

  **Результат:** последний элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLastElementChild(parent := input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3220) · [tree.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1473)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fcd0b9f31fb59b31).

- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L107338)

  operator связи

  **Результат:** pointer на данные, на которые есть ссылка по этой ссылке

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLinkGetData(lk := input_lk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L538) · [list.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25ba63f15b6abe4b).

- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L102488)

  Вставьте данные в упорядоченный список в конце для этого значения.

  **Результат:** 0 в случае успеха, 1 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListAppend(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L271) · [list.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9c1511116b8a62a).

- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L107408)

  Удалить все данные в списке

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListClear(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L378) · [list.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e517b3bfd524ba4b).

- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L107352)

  Переместить все элементы из старого списка в новый список

  **Результат:** 0 в случае успеха 1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListCopy(cur := input_cur; old := input_old)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L686) · [list.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2915a8b2e0be1ae).

- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L99158)

  Создание/Удаление

  **Результат:** новый список или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListCreate(deallocator := input_deallocator; compare := input_compare)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L167) · [list.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b1cdb64d6e074ee3).

- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L107414)

  Удаляет список и связанные с ним данные

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListDelete(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L297) · [list.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ddf02709b68228b).

- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L107449)

  Дублировать список

  **Результат:** новая копия списка или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListDup(old := input_old)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L659) · [list.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b05e23c503bb82f7).

- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L107374)

  Список пуст?

  **Результат:** 1, если список пуст, 0, если не пуст, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListEmpty(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L399) · [list.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a928c05878d4772).

- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L107392)

  Получить последний элемент в списке

  **Результат:** последний элемент в списке или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListEnd(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L427) · [list.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44f8253e70013515).

- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L107399)

  Получить первый элемент в списке

  **Результат:** первый элемент в списке или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListFront(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L413) · [list.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8a2bca09bc70f6f).

- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L107363)

  включить все элементы второго списка в первый и очистить второй список

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListMerge(l1 := input_l1; l2 := input_l2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L645) · [list.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa0c8dcd62ab022b).

- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L107420)

  Удаляет последний элемент в списке

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPopBack(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L472) · [list.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bb4819c59764b94).

- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L107426)

  Удаляет первый элемент в списке

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPopFront(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L460) · [list.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1d151ff89bdc870e).

- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L102504)

  добавить новые данные в конец списка

  **Результат:** 1 в случае успеха, 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPushBack(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L511) · [list.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d66b6b366bd8ac57).

- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L102512)

  добавить новые данные в начало списка

  **Результат:** 1 в случае успеха, 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListPushFront(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L484) · [list.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53fe4fdaf0d80857).

- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L102520)

  Удалить все instance, связанные с данными в списке.

  **Результат:** номер освобождения или 0, если не найден

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveAll(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L358) · [list.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9964e6832b790735).

- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L102528)

  Удалить первый instance, связанный с данными в списке.

  **Результат:** 1, если произошло освобождение, или 0, если не найдено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveFirst(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L312) · [list.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_07fa8117a66ff0ef).

- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L102536)

  Удалить последний instance, связанный с данными в списке.

  **Результат:** 1, если произошло освобождение, или 0, если не найдено.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListRemoveLast(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L335) · [list.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aff2217952b0ae4e).

- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L107432)

  Продвинутые operator

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverse(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L552) · [list.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3d0263c692fface).

- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L102549)

  Найдите в списке в обратном порядке существующее значение `data`.

  **Результат:** значение, связанное с `data` или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverseSearch(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L224) · [list.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_84c5fd96decfcd75).

- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L102466)

  Пройдитесь по всему элементу списка в обратном порядке и примените к нему function walker.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListReverseWalk(l := input_l; walker := input_walker; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L625) · [list.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bebdd7bae9e56a3d).

- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L102557)

  Основные operator

  **Результат:** значение, связанное с `data` или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSearch(l := input_l; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L205) · [list.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e62dc7e33ef2e39).

- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L107381)

  Получить количество элементов в списке

  **Результат:** количество элементов в списке или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSize(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L441) · [list.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e298523fd350acf0).

- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L107438)

  Сортировка всех элементов в списке

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListSort(l := input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L576) · [list.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5071cd40d29234a).

- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L102474)

  Пройдитесь по всему элементу первого от первого до последнего и примените к нему function walker

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlListWalk(l := input_l; walker := input_walker; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [list.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/list.c#L605) · [list.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f889536a71a16cb6).

- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L107577)

  Найдите ближайшего следующего родственного элемента, который является элементом.

  **Результат:** родственный или NULL, если родственный брат не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNextElementSibling(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3287) · [tree.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11d076afb9fd2934).

- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L98952)

  Найдите значение атрибута элемента.

  **Результат:** 0 в случае успеха, 1, если атрибут не найден, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeGetAttrValue(node := input_node; name := input_name; nsUri := input_nsUri; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6336) · [tree.h:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58a3c5d2c8e46b7b).

- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L98838)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeListGetRawString(doc := input_doc; list := input_list; inLine := input_inLine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1b99f6d78876c52c).

- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L101310)

  Сериализует дочерние элементы атрибутов (текстовые узлы и узлы ссылок на сущности) в string.

  **Результат:** string или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeListGetString(doc := input_doc; list := input_list; inLine := input_inLine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1355) · [tree.h:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2c0f8e199313aa7).

- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L107584)

  Найдите ближайшего предыдущего брата, который является элементом.

  **Результат:** родственный или NULL, если родственный брат не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPreviousElementSibling(node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:3253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L3253) · [tree.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05f5caae212c3efe).

- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97435)

  Регистрирует callback для создания узла

  **Результат:** старое значение function регистрации

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterNodeDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:8873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L8873) · [tree.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c320ab06c29508f).

- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L97498)

  Установите глобальный уровень сжатия на основе ZLIB.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetCompressMode(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6718) · [tree.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_758a2676e851b5fe).

- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L101362)

  Установите уровень сжатия документа на основе ZLIB.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetDocCompressMode(doc := input_doc; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6689) · [tree.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1420)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c5b10f7c878c64a).

- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97355)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefDeregisterNodeDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1084) · [tree.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_902b576e1bd8f084).

- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L97442)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefRegisterNodeDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1061) · [tree.h:1485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1485)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d236397b0d879e62).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
