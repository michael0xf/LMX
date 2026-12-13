# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107023) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107358) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `cur`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `recursive` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L111532)

  Скопируйте документ. Если рекурсивно, дерево содержимого также будет скопировано, а также DTD, namespace и объекты.

  **Результат:** скопированный документ или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L111532):**

  ```lm2
  document\xml\libxml2\xmlCopyDoc(input_doc input_recursive)
  ```

  **Реализация C:** [tree.c:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4318)

  Источник: [tree.c:4308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4308) · [tree.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1028) · [Адаптер LMX: document.lm2:111523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_362d2ee17578207c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L118862)

  Скопируйте namespace.

  **Результат:** скопированное namespace или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L118862):**

  ```lm2
  document\xml\libxml2\xmlCopyNamespace(input_cur)
  ```

  **Реализация C:** [tree.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3616)

  Источник: [tree.c:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3608) · [tree.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1198) · [Адаптер LMX: document.lm2:118855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b007b1501d98a2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L118869)

  Скопируйте список namespace.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L118869):**

  ```lm2
  document\xml\libxml2\xmlCopyNamespaceList(input_cur)
  ```

  **Реализация C:** [tree.c:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3638)

  Источник: [tree.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3630) · [tree.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:118855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a687f9584769418f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113025)

  Скопируйте узел.

  **Результат:** скопированный узел или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113025):**

  ```lm2
  document\xml\libxml2\xmlCopyNode(input_node input_recursive)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `extended` — это 0, сделайте неполную копию.

  Если `extended` — это 1, создайте глубокую копию (свойства, namespace и дочерние элементы, если применимо).

  Если `extended` — это 2, создайте неполную копию, включая свойства и namespace элементов.

  Использование этой function — DISCOURAGED в пользу #xmlDocCopyNode.

  </details>

  **Реализация C:** [tree.c:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4146)

  Источник: [tree.c:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4128) · [tree.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1089) · [Адаптер LMX: document.lm2:113016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6b30f8cf82abf26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L118741)

  Скопируйте список узлов и всех дочерних узлов.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L118741):**

  ```lm2
  document\xml\libxml2\xmlCopyNodeList(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlDocCopyNodeList.

  </details>

  **Реализация C:** [tree.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4199)

  Источник: [tree.c:4190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4190) · [tree.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1099) · [Адаптер LMX: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbfff7a2776f7d24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L113223)

  Создайте копию атрибута. Эта function устанавливает родительский pointer копии на `target`, но не устанавливает атрибут целевого элемента. Пользователям следует рассмотреть возможность установки атрибута путем последующего вызова #xmlAddChild или сброса родительского pointer на NULL.

  **Результат:** скопированный атрибут или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L113223):**

  ```lm2
  document\xml\libxml2\xmlCopyProp(input_target input_cur)
  ```

  **Реализация C:** [tree.c:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3792)

  Источник: [tree.c:3779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3779) · [tree.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1020) · [Адаптер LMX: document.lm2:113212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1a3aab78f856a88).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L113232)

  Создайте копию списка атрибутов. Эта function устанавливает родительские pointer скопированных атрибутов на `target`, но не устанавливает атрибуты в целевом элементе.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L113232):**

  ```lm2
  document\xml\libxml2\xmlCopyPropList(input_target input_cur)
  ```

  **Реализация C:** [tree.c:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3807)

  Источник: [tree.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3796) · [tree.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1023) · [Адаптер LMX: document.lm2:113212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_decbb92826787090).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L118306)

  Освободите документ, включая все дочерние элементы и связанные DTD.

  **Форма вызова [`xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L118306):**

  ```lm2
  document\xml\libxml2\xmlFreeDoc(input_cur)
  ```

  **Реализация C:** [tree.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-923)

  Источник: [tree.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-917) · [tree.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-996) · [Адаптер LMX: document.lm2:118301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58eee0b058b54235).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L118705)

  Освободите узел, включая всех дочерних элементов.

  **Форма вызова [`xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L118705):**

  ```lm2
  document\xml\libxml2\xmlFreeNode(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не отключает узел от дерева. Сначала вызовите #xmlUnlinkNode, если только `cur` не является корневым узлом.

  </details>

  **Реализация C:** [tree.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3418)

  Источник: [tree.c:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3409) · [tree.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1168) · [Адаптер LMX: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118700)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf6bdbf4393c2e37).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L118711)

  Освободите список узлов, включая всех дочерних узлов.

  **Форма вызова [`xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L118711):**

  ```lm2
  document\xml\libxml2\xmlFreeNodeList(input_cur)
  ```

  **Реализация C:** [tree.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3328)

  Источник: [tree.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3322) · [tree.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1166) · [Адаптер LMX: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118700)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_210620a1046dbd97).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L118878)

  Освободите object xmlNs.

  **Форма вызова [`xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L118878):**

  ```lm2
  document\xml\libxml2\xmlFreeNs(input_cur)
  ```

  **Реализация C:** [tree.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-595)

  Источник: [tree.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-589) · [tree.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-990) · [Адаптер LMX: document.lm2:118873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa34eab07bf93660).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L118884)

  Освободите список object xmlNs.

  **Форма вызова [`xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L118884):**

  ```lm2
  document\xml\libxml2\xmlFreeNsList(input_cur)
  ```

  **Реализация C:** [tree.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-610)

  Источник: [tree.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-604) · [tree.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-992) · [Адаптер LMX: document.lm2:118873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_810a66e05e377a6c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L118044)

  Освободите атрибут, включая всех дочерних элементов.

  **Форма вызова [`xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L118044):**

  ```lm2
  document\xml\libxml2\xmlFreeProp(input_cur)
  ```

  **Реализация C:** [tree.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1684)

  Источник: [tree.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1678) · [tree.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1018) · [Адаптер LMX: document.lm2:118039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7c60e24626d7b66a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L118050)

  Освободите список атрибутов, включая всех дочерних элементов.

  **Форма вызова [`xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L118050):**

  ```lm2
  document\xml\libxml2\xmlFreePropList(input_cur)
  ```

  **Реализация C:** [tree.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1668)

  Источник: [tree.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1662) · [tree.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1016) · [Адаптер LMX: document.lm2:118039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc5fa3e0cde695c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L111690)

  Создайте узел раздела CDATA.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L111690):**

  ```lm2
  document\xml\libxml2\xmlNewCDataBlock(input_doc input_content input_len)
  ```

  **Реализация C:** [tree.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2380)

  Источник: [tree.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2370) · [tree.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:111679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111679)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_643fd01d692fad97).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L111674)

  Создайте пустой узел ссылки на объект.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L111674):**

  ```lm2
  document\xml\libxml2\xmlNewCharRef(input_doc input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function MISNAMED. Он создает не ссылку на символ, а ссылку на сущность.

  Эта function не пытается найти объект в `doc`.

  Также обрабатываются имена объектов, такие как `&entity;`.

  </details>

  **Реализация C:** [tree.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2175)

  Источник: [tree.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2159) · [tree.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1083) · [Адаптер LMX: document.lm2:111665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111665)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6910af5cb1030580).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L113366)

  Создайте новый дочерний элемент и добавьте его к родительскому элементу.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L113366):**

  ```lm2
  document\xml\libxml2\xmlNewChild(input_parent input_ns input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `ns` — NULL, вновь созданный элемент наследует namespace родительского элемента.

  Ожидается, что `content`, если он указан, будет действительным значением атрибута XML, возможно, содержащим ссылки на символы и сущности. Текст и узел ссылки на сущность будут добавлены к дочернему элементу, см. #xmlNewDocNode.

  </details>

  **Реализация C:** [tree.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2673)

  Источник: [tree.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2654) · [tree.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1050) · [Адаптер LMX: document.lm2:113354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113354)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_233de1a197a957ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L117459)

  Использование этой function — DISCOURAGED в пользу #xmlNewDocComment.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L117459):**

  ```lm2
  document\xml\libxml2\xmlNewComment(input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте узел комментариев.

  </details>

  **Реализация C:** [tree.c:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2342)

  Источник: [tree.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2332) · [tree.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1077) · [Адаптер LMX: document.lm2:117452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117452)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4f77305ad0a6b04).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L117879)

  Создает новый документ XML. Если используется версия NULL, `"1.0"` .

  **Результат:** новый документ или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L117879):**

  ```lm2
  document\xml\libxml2\xmlNewDoc(input_version)
  ```

  **Реализация C:** [tree.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-880)

  Источник: [tree.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-873) · [tree.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-994) · [Адаптер LMX: document.lm2:117872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117872)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_612297b875ffd79a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L111613)

  Создайте узел комментариев.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L111613):**

  ```lm2
  document\xml\libxml2\xmlNewDocComment(input_doc input_content)
  ```

  **Реализация C:** [tree.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2415)

  Источник: [tree.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2406) · [tree.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1074) · [Адаптер LMX: document.lm2:111604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfc52e4f8a7ce335).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L118328)

  Создайте узел фрагмента документа.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L118328):**

  ```lm2
  document\xml\libxml2\xmlNewDocFragment(input_doc)
  ```

  **Реализация C:** [tree.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2008)

  Источник: [tree.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2000) · [tree.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1111) · [Адаптер LMX: document.lm2:118321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_945ac14c1292e53b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L112209)

  Создание новых узлов.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L112209):**

  ```lm2
  document\xml\libxml2\xmlNewDocNode(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте узел элемента.

  Ожидается, что `content`, если он указан, будет действительным значением атрибута XML, возможно, содержащим ссылки на символы и сущности. Синтаксические ошибки и ссылки на необъявленные сущности игнорируются молча.
  Обрабатываются только ссылки, вложенные элементы, комментарии или PI — нет. См. альтернативу #xmlNewDocRawNode.

  Общие замечания по созданию object:

  Каждый узел и все его дочерние элементы связаны с одним и тем же документом. Документ должен быть предоставлен при создании узлов, чтобы избежать снижения производительности при добавлении узла в дерево документа. Обратите внимание, что документу принадлежат только узлы, доступные из корневого узла. Несвязанные поддеревья необходимо освобождать вручную.

  </details>

  **Реализация C:** [tree.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1899)

  Источник: [tree.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1874) · [tree.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:112197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_117267ba699ea44c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L112237)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L112237):**

  ```lm2
  document\xml\libxml2\xmlNewDocNodeEatName(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично #xmlNewDocNode, но string `name` будет использоваться напрямую, без копирования. Становится владельцем `name`, который также будет освобожден в случае ошибки.

  </details>

  **Реализация C:** [tree.c:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1943)

  Источник: [tree.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1928) · [tree.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:112224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_623c92447acb685b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L111758)

  Создайте object инструкции обработки.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L111758):**

  ```lm2
  document\xml\libxml2\xmlNewDocPI(input_doc input_name input_content)
  ```

  **Реализация C:** [tree.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1753)

  Источник: [tree.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1743) · [tree.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:111748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa7c61aad075ca7d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L111772)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова [`xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L111772):**

  ```lm2
  document\xml\libxml2\xmlNewDocProp(input_doc input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ожидается, что `value`, если он указан, будет действительным значением атрибута XML, возможно, содержащим ссылки на символы и сущности. Синтаксические ошибки и ссылки на необъявленные сущности игнорируются молча.
  Если вы хотите передать необработанную string, см. #xmlNewProp.

  </details>

  **Реализация C:** [tree.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1621)

  Источник: [tree.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1606) · [tree.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:111762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111762)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8368aa78900eeb54).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L112219)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L112219):**

  ```lm2
  document\xml\libxml2\xmlNewDocRawNode(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если указано, `value` должен быть необработанной string без экранирования.

  </details>

  **Реализация C:** [tree.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1976)

  Источник: [tree.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1963) · [tree.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1106) · [Адаптер LMX: document.lm2:112197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_026fec5d18c4ade0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L110223)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L110223):**

  ```lm2
  document\xml\libxml2\xmlNewDocText(input_doc input_content)
  ```

  **Реализация C:** [tree.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2269)

  Источник: [tree.c:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2260) · [tree.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1055) · [Адаптер LMX: document.lm2:110214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3e60398fafe5fec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L111699)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L111699):**

  ```lm2
  document\xml\libxml2\xmlNewDocTextLen(input_doc input_content input_len)
  ```

  **Реализация C:** [tree.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2324)

  Источник: [tree.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2314) · [tree.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1067) · [Адаптер LMX: document.lm2:111679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111679)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4806befefb8d720c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L113408)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L113408):**

  ```lm2
  document\xml\libxml2\xmlNewNode(input_ns input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlNewDocNode.

  </details>

  **Реализация C:** [tree.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1817)

  Источник: [tree.c:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1806) · [tree.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1044) · [Адаптер LMX: document.lm2:113399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113399)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de4d722575bfbf6d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L113422)

  Создайте узел элемента.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L113422):**

  ```lm2
  document\xml\libxml2\xmlNewNodeEatName(input_ns input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlNewDocNodeEatName.

  Аналогично #xmlNewNode, но string `name` будет использоваться напрямую, без копирования. Становится владельцем `name`, который также будет освобожден в случае ошибки.

  </details>

  **Реализация C:** [tree.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1836)

  Источник: [tree.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1821) · [tree.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1047) · [Адаптер LMX: document.lm2:113413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_81da2fd7c7441b17).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L113184)

  Создайте новое namespace. Для namespace по умолчанию `prefix` должно быть NULL. namespace URI в `href` не проверяется. Вы должны обязательно передать действительный URI.

  **Результат:** новый pointer namespace или NULL, если argument недопустимы, префикс уже используется или не удалось выделить memory.

  **Форма вызова [`xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L113184):**

  ```lm2
  document\xml\libxml2\xmlNewNs(input_node input_href input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если указан `node`, это должен быть узел элемента. namespace будет добавлено к объявлениям namespace узла. Это ошибка, если узел уже имеет определение префикса или namespace по умолчанию.

  </details>

  **Реализация C:** [tree.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-517)

  Источник: [tree.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-500) · [tree.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:113172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_85ce1f72e8fc56ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L113340)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова [`xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L113340):**

  ```lm2
  document\xml\libxml2\xmlNewNsProp(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если указано, `value` должен быть необработанной string без экранирования.

  Если указан `node`, созданный атрибут будет добавлен без проверки повторяющихся имен. Если `node` не является элементом, это ошибка.

  </details>

  **Реализация C:** [tree.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1571)

  Источник: [tree.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1554) · [tree.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1006) · [Адаптер LMX: document.lm2:113328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ae9c86d7615a1b5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L113394)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова [`xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L113394):**

  ```lm2
  document\xml\libxml2\xmlNewNsPropEatName(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично #xmlNewNsProp, но string `name` будет использоваться напрямую, без копирования. Становится владельцем `name`, который также будет освобожден в случае ошибки.

  </details>

  **Реализация C:** [tree.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1596)

  Источник: [tree.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1581) · [tree.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1011) · [Адаптер LMX: document.lm2:113381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1a6ab7d1dfb54753).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L117533)

  Создайте узел инструкций обработки.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L117533):**

  ```lm2
  document\xml\libxml2\xmlNewPI(input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlNewDocPI.

  </details>

  **Реализация C:** [tree.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1802)

  Источник: [tree.c:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1791) · [tree.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1064) · [Адаптер LMX: document.lm2:117525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117525)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fbca59987603ebe6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L113198)

  Создайте узел атрибута.

  **Результат:** pointer на атрибут или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова [`xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L113198):**

  ```lm2
  document\xml\libxml2\xmlNewProp(input_node input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если указано, `value` должен быть необработанной string без экранирования.

  Если указан `node`, созданный атрибут будет добавлен без проверки повторяющихся имен. Если `node` не является элементом, это ошибка.

  </details>

  **Реализация C:** [tree.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1545)

  Источник: [tree.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1529) · [tree.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1002) · [Адаптер LMX: document.lm2:113188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e591237b2c542fda).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L110260)

  Создайте новый узел ссылки на объект, связав результат с объектом в `doc`, если он найден.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L110260):**

  ```lm2
  document\xml\libxml2\xmlNewReference(input_doc input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Также обрабатываются имена объектов, такие как `&entity;`.

  </details>

  **Реализация C:** [tree.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2209)

  Источник: [tree.c:2197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2197) · [tree.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1086) · [Адаптер LMX: document.lm2:110251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7e8d4021d11e9c26).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L117466)

  Создайте текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L117466):**

  ```lm2
  document\xml\libxml2\xmlNewText(input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlNewDocText.

  </details>

  **Реализация C:** [tree.c:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2037)

  Источник: [tree.c:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2027) · [tree.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1058) · [Адаптер LMX: document.lm2:117452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117452)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7aa8315f405f0aaa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L113376)

  Создайте новый дочерний элемент и добавьте его к родительскому элементу.

  **Результат:** pointer на новый object узла или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L113376):**

  ```lm2
  document\xml\libxml2\xmlNewTextChild(input_parent input_ns input_name input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `ns` — NULL, вновь созданный элемент наследует namespace родительского элемента.

  Если указан `content`, к дочернему элементу будет добавлен текстовый узел, см. #xmlNewDocRawNode.

  </details>

  **Реализация C:** [tree.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2082)

  Источник: [tree.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2065) · [tree.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1101) · [Адаптер LMX: document.lm2:113354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113354)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4896354661031693).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L109898)

  Создайте новый текстовый узел.

  **Результат:** pointer на новый object узла или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L109898):**

  ```lm2
  document\xml\libxml2\xmlNewTextLen(input_content input_len)
  ```

  <a id="worked-capi_9ca2a367d122b4fb"></a>
  **Пример на LMX · `xmlNewTextLen`**

  Сохраним адрес, возвращённый `xmlNewTextLen`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlNode: address := document\xml\libxml2\xmlNewTextLen(content len)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этой function — DISCOURAGED в пользу #xmlNewDocTextLen.

  </details>

  **Реализация C:** [tree.c:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2288)

  Источник: [tree.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2277) · [tree.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1071) · [Адаптер LMX: document.lm2:109889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109889)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ca2a367d122b4fb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L118798)

  Отсоедините `cur` и добавьте его к дочерним элементам `parent`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова [`xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L118798):**

  ```lm2
  document\xml\libxml2\xmlAddChild(input_parent input_cur)
  ```

  <a id="worked-capi_e810c89c2d8f8eed"></a>
  **Пример на LMX · `xmlAddChild`**

  Сохраним адрес, возвращённый `xmlAddChild`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlNode: address := document\xml\libxml2\xmlAddChild(parent cur)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `cur` является текстовым узлом, его можно объединить с соседним текстовым узлом и освободить. В этом случае возвращается текстовый узел, содержащий объединенное содержимое.

  Если `cur` является узлом атрибута, он добавляется к атрибутам `parent`. Если список атрибутов содержит атрибут с именем, соответствующим `cur`, старый атрибут уничтожается.

  До версии 2.13 эта function не отсоединяла `cur` перед его перемещением. Вызывающие должны вручную отключить узел, если у него есть одноуровневые узлы.

  Общие примечания:

  Операции перемещения, такие как #xmlAddChild, могут привести к тому, что узлы элементов или атрибутов будут ссылаться на namespace, которые не объявлены ни в одном из их предков. Это может привести к ошибкам использования после освобождения, если элементы, содержащие объявления, будут освобождены позже, особенно при перемещении узлов из одного документа в другой. Вам следует рассмотреть возможность вызова #xmlReconciliateNs после операции перемещения, чтобы нормализовать namespace. Другой вариант – позвонить
  #xmlDOMWrapAdoptNode с целевым родителем перед перемещением узла.

  По большей части операции перемещения не проверяют корректность полученной древовидной structure. Пользователи должны убедиться, что родительские узлы получают только дочерние узлы допустимых type. Вставленные дочерние узлы никогда не должны быть предками родительского узла, чтобы избежать циклов в древовидной structure. В общем, в качестве родительских узлов следует использовать только документ, фрагменты документа, элементы и атрибуты.

  Если при перемещении узла между документами происходит сбой при memory allocation, содержимое узла будет повреждено и связь с ним будет отключена. В этом случае узел необходимо освободить вручную.

  Перемещение DTD между документами не поддерживается.

  </details>

  **Реализация C:** [tree.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3098)

  Источник: [tree.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3052) · [tree.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1139) · [Адаптер LMX: document.lm2:118789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e810c89c2d8f8eed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L118806)

  Добавьте список узлов к другому узлу.

  **Результат:** последний дочерний элемент или NULL в случае ошибки.

  **Форма вызова [`xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L118806):**

  ```lm2
  document\xml\libxml2\xmlAddChildList(input_parent input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlAddChild.

  </details>

  **Реализация C:** [tree.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2987)

  Источник: [tree.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2977) · [tree.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1142) · [Адаптер LMX: document.lm2:118789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a3b623e67a4d18fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L118678)

  Отключает `cur` и вставляет его как следующего родственного элемента после `prev`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова [`xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L118678):**

  ```lm2
  document\xml\libxml2\xmlAddNextSibling(input_cur input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от #xmlAddChild эта function не объединяет текстовые узлы.

  Если `cur` является узлом атрибута, он вставляется после атрибута `prev`. Если список атрибутов содержит атрибут с именем, соответствующим `cur`, старый атрибут уничтожается.

  См. примечания в #xmlAddChild.

  </details>

  **Реализация C:** [tree.c:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2893)

  Источник: [tree.c:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2876) · [tree.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1154) · [Адаптер LMX: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d022b4a751bace1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L118687)

  Отключает `cur` и вставляет его как предыдущий одноуровневый элемент перед `next`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова [`xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L118687):**

  ```lm2
  document\xml\libxml2\xmlAddPrevSibling(input_cur input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от #xmlAddChild эта function не объединяет текстовые узлы.

  Если `cur` является узлом атрибута, он вставляется перед атрибутом `next`. Если список атрибутов содержит атрибут с именем, соответствующим `cur`, старый атрибут уничтожается.

  См. примечания в #xmlAddChild.

  </details>

  **Реализация C:** [tree.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2922)

  Источник: [tree.c:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2905) · [tree.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1148) · [Адаптер LMX: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8a7fc318d1ffc2d3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L118696)

  Отключает `cur` и вставляет его как последний родственный элемент `node`.

  **Результат:** `cur` или родственный, если `cur` был объединен. Возвращает NULL, если argument недопустимы или не удалось выделить memory.

  **Форма вызова [`xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L118696):**

  ```lm2
  document\xml\libxml2\xmlAddSibling(input_cur input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `cur` является текстовым узлом, его можно объединить с соседним текстовым узлом и освободить. В этом случае возвращается текстовый узел, содержащий объединенное содержимое.

  Если `cur` является узлом атрибута, он добавляется к списку атрибутов, содержащему `node`. Если список атрибутов содержит атрибут с именем, соответствующим `cur`, старый атрибут уничтожается.

  См. примечания в #xmlAddChild.

  </details>

  **Реализация C:** [tree.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2953)

  Источник: [tree.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2934) · [tree.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_82ef6d6387bca684).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L111411)

  Исправьте namespace перед перемещением узла.

  **Результат:** 0, если операция прошла успешно, 1, если указан узел неподдерживаемого type, 2, если указан узел еще не поддерживаемого type, и -1, если указан API/внутренние ошибки.

  **Форма вызова [`xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L111411):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapAdoptNode(input_ctxt input_sourceDoc input_node input_destDoc input_destParent input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки на ns-decl, выходящие за рамки области действия, переопределяются и указывают на `destDoc`:
  Если задан `destParent`, то используются записи nsDef на узлах-элементах.
  Если *не* задан `destParent`, то используются записи `destDoc->oldNs`. Это тот случай, когда у вас есть несвязанный узел и вы просто хотите переместить его в context.

  Если задан `destParent`, это гарантирует, что namespace дерева правильно сформировано, путем создания дополнительных ns-decl там, где это необходимо.
  Обратите внимание: поскольку префиксы уже существующих ns-decl могут быть
  затененный этим процессом, он может нарушить QNames в значениях атрибутов или содержимом элемента.

  Примечание. Эта function не подвергалась тщательному тестированию.

  </details>

  **Реализация C:** [tree.c:8760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8760)

  Источник: [tree.c:8731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8731) · [tree.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1441) · [Адаптер LMX: document.lm2:111393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f431d60a2e69a6d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L111388)

  **Форма вызова [`xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L111388):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapCloneNode(input_ctxt input_sourceDoc input_node input_clonedNode input_destDoc input_destParent input_deep input_options)
  ```

  **Реализация C:** [tree.c:8154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8154)

  Источник: [tree.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1453) · [Адаптер LMX: document.lm2:111368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a45bf50ceda98da).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L111426)

  **Форма вызова [`xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L111426):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapReconcileNamespaces(input_ctxt input_elem input_options)
  ```

  **Реализация C:** [tree.c:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-7609)

  Источник: [tree.h:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1437) · [Адаптер LMX: document.lm2:111416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf53da052fbdc93f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L111363)

  **Форма вызова [`xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L111363):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapRemoveNode(input_ctxt input_doc input_node input_options)
  ```

  **Реализация C:** [tree.c:7095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-7095)

  Источник: [tree.h:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1448) · [Адаптер LMX: document.lm2:111351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2d270488828b092c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L112002)

  Обработка namespace.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L112002):**

  ```lm2
  document\xml\libxml2\xmlReconciliateNs(input_doc input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет, что все namespace, объявленные в данном дереве, объявлены правильно. Это необходимо, например, после операций копирования или вырезания, а затем вставки. Поддерево может по-прежнему содержать pointer на объявления namespace вне поддерева или на недействительные/замаскированные. Насколько это возможно, function пытается повторно использовать существующие namespace, найденные в новой среде. Если это невозможно, новые namespace переобъявляются на `tree` в верхней части данного поддерева.

  </details>

  **Реализация C:** [tree.c:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6003)

  Источник: [tree.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5989) · [tree.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1316) · [Адаптер LMX: document.lm2:111993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_154a0b6a8da96057).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L118767)

  Отсоедините старый узел. Если указан `cur`, он отсоединяется и вставляется вместо `old`.

  **Результат:** `old` или NULL, если argument недопустимы или при memory allocation произошел сбой.

  **Форма вызова [`xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L118767):**

  ```lm2
  document\xml\libxml2\xmlReplaceNode(input_old input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если у `old` нет родителя, это ошибка.

  В отличие от #xmlAddChild, эта function не объединяет текстовые узлы и не удаляет повторяющиеся атрибуты.

  См. примечания в #xmlAddChild.

  </details>

  **Реализация C:** [tree.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3559)

  Источник: [tree.c:3542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3542) · [tree.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:118759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e14a8dc91065243).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L113247)

  Свяжите все поддеревья в `list` с новым документом.

  **Результат:** 0 об успехе. Если при memory allocation произошел сбой, возвращается -1.
  В случае сбоя все поддеревья будут обновлены, но некоторые string могут быть потеряны.

  **Форма вызова [`xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L113247):**

  ```lm2
  document\xml\libxml2\xmlSetListDoc(input_list input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Внутреннюю function см. #xmlSetTreeDoc.

  </details>

  **Реализация C:** [tree.c:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2635)

  Источник: [tree.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2623) · [tree.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1173) · [Адаптер LMX: document.lm2:113237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33d3de11931247e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L113261)

  Свяжите все узлы дерева с новым документом.

  **Результат:** 0 об успехе. Если при memory allocation произошел сбой, возвращается -1.
  В случае сбоя будет обновлено все дерево, но некоторые string могут быть потеряны.

  **Форма вызова [`xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L113261):**

  ```lm2
  document\xml\libxml2\xmlSetTreeDoc(input_tree input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это внутренняя function, которую не следует использовать. Он вызывается такими function, как #xmlAddChild, #xmlAddSibling или
  #xmlReplaceNode. `tree`  должен быть корневым узлом несвязанного поддерева.

  Также скопируйте string из словаря старого документа и удалите атрибуты ID из старой таблицы ID.

  </details>

  **Реализация C:** [tree.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2587)

  Источник: [tree.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-2569) · [tree.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:113251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e58a70a53e13e6f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L118717)

  Отсоединить узел от его дерева.

  **Форма вызова [`xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L118717):**

  ```lm2
  document\xml\libxml2\xmlUnlinkNode(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Узел не освобождается. Если он не вставлен повторно, им необходимо управлять вручную и в конечном итоге освободить, вызвав #xmlFreeNode.

  </details>

  **Реализация C:** [tree.c:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3518)

  Источник: [tree.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3509) · [tree.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1157) · [Адаптер LMX: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118700)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7632ec53cad426f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Атрибуты, пространства имён и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `buf`, `buffer`, `data`, `string`, `l` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L111004)

  **Форма вызова [`xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L111004):**

  ```lm2
  document\xml\libxml2\xmlAttrSerializeTxtContent(input_buf input_doc input_attr input_string)
  ```

  **Реализация C:** [xmlsave.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2159)

  Источник: [tree.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1310) · [Адаптер LMX: document.lm2:110994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10b95cb24a3d620a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L117378)

  Несколько общедоступных процедур для xmlBuf. Поскольку предполагается, что они будут использоваться в основном внутри компании, большая часть процедур находится внутри buf.h.

  **Результат:** внутреннее содержимое или NULL в случае ошибки

  **Форма вызова [`xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L117378):**

  ```lm2
  document\xml\libxml2\xmlBufContent(input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить pointer на содержимое buffer.

  </details>

  **Реализация C:** [buf.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-362)

  Источник: [buf.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-355) · [tree.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1560) · [Адаптер LMX: document.lm2:117370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4a27e3ad0e5b2275).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L110791)

  Добавьте строковое значение узла к `buf`. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L110791):**

  ```lm2
  document\xml\libxml2\xmlBufGetNodeContent(input_buf input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки на сущности заменяются.

  </details>

  **Реализация C:** [tree.c:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5204)

  Источник: [tree.c:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5191) · [tree.h:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1272) · [Адаптер LMX: document.lm2:110781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110781)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_38c358ab9c666103).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L117401)

  Получить pointer на содержимое buffer.

  **Результат:** внутреннее содержание

  **Форма вызова [`xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L117401):**

  ```lm2
  document\xml\libxml2\xmlBufferContent(input_buf)
  ```

  **Реализация C:** [buf.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-938)

  Источник: [buf.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-931) · [tree.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1542) · [Адаптер LMX: document.lm2:117394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c9c1519b020cc15a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L111146)

  **Форма вызова [`xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L111146):**

  ```lm2
  document\xml\libxml2\xmlBufferSetAllocationScheme(input_buf input_scheme)
  ```

  **Реализация C:** [buf.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-780)

  Источник: [tree.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1546) · [Адаптер LMX: document.lm2:111140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06d777ba0c1ebf75).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L110099)

  Создайте QName из префикса и локального имени.

  **Результат:** новая string, которая должна быть освобождена вызывающей стороной, если она отличается от `memory` и `ncname` или NULL в случае ошибки.

  **Форма вызова [`xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L110099):**

  ```lm2
  document\xml\libxml2\xmlBuildQName(input_ncname input_prefix input_memory input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает QName `prefix:ncname` в `memory`, если достаточно места и префикс не NULL и не пуст, в противном случае выделяется новая string.
  Если префикс NULL или пустой, возвращается ncname.

  </details>

  **Реализация C:** [tree.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-169)

  Источник: [tree.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-154) · [tree.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-957) · [Адаптер LMX: document.lm2:110086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110086)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_31a3ba2f5777c1fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L116889)

  Получите схему распределения buffer.

  **Результат:** текущая схема распределения

  **Форма вызова [`xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L116889):**

  ```lm2
  document\xml\libxml2\xmlGetBufferAllocationScheme()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: схемы распределения были удалены.

  </details>

  **Реализация C:** [buf.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-642)

  Источник: [buf.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-634) · [tree.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1499) · [Адаптер LMX: document.lm2:116882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116882)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1ad5f505f91d61f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L110424)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова [`xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L110424):**

  ```lm2
  document\xml\libxml2\xmlGetNoNsProp(input_node input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сущности подменяются. Возвращаемое значение должно быть освобождено вызывающей стороной.

  Эта function ищет в объявлениях атрибутов DTD значения \#FIXED или значения объявлений по умолчанию.

  Эта function аналогична #xmlGetProp, за исключением того, что она принимает только атрибут без namespace.

  Примечание. Эта function не позволяет отличить ошибки malloc от отсутствующих атрибутов. Более надежно использовать #xmlNodeGetAttrValue.

  </details>

  **Реализация C:** [tree.c:6424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6424)

  Источник: [tree.c:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6403) · [tree.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1220) · [Адаптер LMX: document.lm2:110415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f13a976b1f496095).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L117985)

  Создайте путь на основе structure для данного узла.

  **Результат:** новый путь или NULL в случае ошибки. Вызывающий должен освободить возвращаемую string

  **Форма вызова [`xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L117985):**

  ```lm2
  document\xml\libxml2\xmlGetNodePath(input_node)
  ```

  **Реализация C:** [tree.c:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4458)

  Источник: [tree.c:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4450) · [tree.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1119) · [Адаптер LMX: document.lm2:117978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_20fe6e352dc588d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L110319)

  Найдите все namespace узла в scope.

  **Результат:** завершающийся array pointer namespace NULL, который должен быть освобожден вызывающим объектом, или NULL, если namespace не найдены или memory allocation не выполнено.

  **Форма вызова [`xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L110319):**

  ```lm2
  document\xml\libxml2\xmlGetNsList(input_doc input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте #xmlGetNsListSafe для улучшения отчетов об ошибках.

  </details>

  **Реализация C:** [tree.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5590)

  Источник: [tree.c:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5578) · [tree.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1191) · [Адаптер LMX: document.lm2:110309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a080036cde7666a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L110349)

  **Форма вызова [`xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L110349):**

  ```lm2
  document\xml\libxml2\xmlGetNsListSafe(input_doc input_node input_out)
  ```

  **Реализация C:** [tree.c:5516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5516)

  Источник: [tree.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1187) · [Адаптер LMX: document.lm2:110339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110339)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2b41c5357b82bf4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L110462)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова [`xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L110462):**

  ```lm2
  document\xml\libxml2\xmlGetNsProp(input_node input_name input_nameSpace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут должен соответствовать указанному namespace. namespace NULL означает, что атрибут не должен иметь namespace.

  Сущности подменяются. Возвращаемое значение должно быть освобождено вызывающей стороной.

  Эта function ищет в объявлении атрибута DTD значения \#FIXED или значения объявления по умолчанию.

  Примечание. Эта function не позволяет отличить ошибки malloc от отсутствующих атрибутов. Более надежно использовать #xmlNodeGetAttrValue.

  </details>

  **Реализация C:** [tree.c:6455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6455)

  Источник: [tree.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6433) · [tree.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1233) · [Адаптер LMX: document.lm2:110452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110452)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8281eaee4990e73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L110432)

  Найдите значение атрибута элемента.

  **Результат:** значение атрибута или NULL, если он не найден или не удалось выделить memory.

  **Форма вызова [`xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L110432):**

  ```lm2
  document\xml\libxml2\xmlGetProp(input_node input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сущности подменяются. Возвращаемое значение должно быть освобождено вызывающей стороной.

  Эта function ищет в объявлениях атрибутов DTD значения \#FIXED или значения объявлений по умолчанию.

  Примечание. Эта function игнорирует namespace. Используйте #xmlGetNsProp или
  #xmlGetNoNsProp для обработки с учетом namespace.

  Примечание. Эта function не позволяет отличить ошибки malloc от отсутствующих атрибутов.

  </details>

  **Реализация C:** [tree.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6394)

  Источник: [tree.c:6373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6373) · [tree.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1223) · [Адаптер LMX: document.lm2:110415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eda37b504d2f9dd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L110448)

  Поиск атрибута элемента.

  **Результат:** атрибут или объявление атрибута или NULL, если ни один из них не найден. Также возвращает NULL, если при memory allocation произошел сбой, что сделало эту function ненадежной.

  **Форма вызова [`xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L110448):**

  ```lm2
  document\xml\libxml2\xmlHasNsProp(input_node input_name input_nameSpace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут должен соответствовать указанному namespace. namespace NULL означает, что атрибут не должен иметь namespace.

  Эта function также ищет в объявлении атрибута DTD значения \#FIXED или значения объявления по умолчанию.

  </details>

  **Реализация C:** [tree.c:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6331)

  Источник: [tree.c:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6314) · [tree.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1229) · [Адаптер LMX: document.lm2:110437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b21980932d1a9fcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L110411)

  Поиск атрибута элемента.

  **Результат:** атрибут или объявление атрибута или NULL, если ни один из них не найден. Также возвращает NULL, если memory allocation не удалось, что делает эту function ненадежной.

  **Форма вызова [`xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L110411):**

  ```lm2
  document\xml\libxml2\xmlHasProp(input_node input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function также ищет в объявлении атрибута DTD значения \#FIXED или значения объявления по умолчанию.

  </details>

  **Реализация C:** [tree.c:6277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6277)

  Источник: [tree.c:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6264) · [tree.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1226) · [Адаптер LMX: document.lm2:110401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3af0b5befaa7e28a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L112880)

  Вставьте данные в упорядоченный список в начале для этого значения.

  **Результат:** 0 в случае успеха, 1 в случае неудачи.

  **Форма вызова [`xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L112880):**

  ```lm2
  document\xml\libxml2\xmlListInsert(input_l input_data)
  ```

  **Реализация C:** [list.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-251)

  Источник: [list.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-243) · [list.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8bdb11ba485aaa1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L113069)

  Добавьте дополнительную подстроку к содержимому узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L113069):**

  ```lm2
  document\xml\libxml2\xmlNodeAddContent(input_cur input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. В отличие от #xmlNodeSetContent, `content`  предполагается, что это необработанный текст, поэтому разрешены неэкранированные специальные символы XML, ссылки на сущности не поддерживаются.

  Это не работает с атрибутами до версии 2.15.

  </details>

  **Реализация C:** [tree.c:5468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5468)

  Источник: [tree.c:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5454) · [tree.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1259) · [Адаптер LMX: document.lm2:113060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc0583d9d7c5b24a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L113143)

  Добавьте дополнительную подстроку к содержимому узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L113143):**

  ```lm2
  document\xml\libxml2\xmlNodeAddContentLen(input_cur input_content input_len)
  ```

  <a id="worked-capi_c1a29d6c5171b1e0"></a>
  **Пример на LMX · `xmlNodeAddContentLen`**

  Проверим, успешно ли завершился вызов `xmlNodeAddContentLen`.

  ```lm2
  int:
      status := document\xml\libxml2\xmlNodeAddContentLen(cur content len)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. В отличие от #xmlNodeSetContentLen, `content`  предполагается, что это необработанный текст, поэтому разрешены неэкранированные специальные символы XML, ссылки на сущности не поддерживаются.

  Это не работает с атрибутами до версии 2.15.

  </details>

  **Реализация C:** [tree.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5419)

  Источник: [tree.c:5404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5404) · [tree.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1262) · [Адаптер LMX: document.lm2:113132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c1a29d6c5171b1e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L110949)

  Добавьте строковое значение узла к `buffer`. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L110949):**

  ```lm2
  document\xml\libxml2\xmlNodeBufGetContent(input_buffer input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки на сущности заменяются.

  </details>

  **Реализация C:** [tree.c:5111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5111)

  Источник: [tree.c:5098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5098) · [tree.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:110939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e27155650db86d27).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L110305)

  См. #xmlNodeGetBaseSafe. Эта function не позволяет отличить ошибки memory allocation от несуществующей базы.

  **Результат:** pointer на базу URL или NULL, если не найден. Вызывающий объект должен освободить memory с помощью #xmlFree.

  **Форма вызова [`xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L110305):**

  ```lm2
  document\xml\libxml2\xmlNodeGetBase(input_doc input_cur)
  ```

  **Реализация C:** [tree.c:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5091)

  Источник: [tree.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5081) · [tree.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1290) · [Адаптер LMX: document.lm2:110295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110295)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68bf15bda58e9a97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L110368)

  Ищет базу URI. Код должен работать как с документами XML, так и с HTML, даже если базовые механизмы совершенно разные. Он возвращает базу, определенную в разделах RFC 2396  "5.1.1. Base URI within Document Content" и "5.1.2. Base URI from the Encapsulating Entity". Однако он не возвращает базу документов (в данном случае 5.1.3),  используйте `doc->URL`.

  **Результат:** 0 в случае успеха, 1, если URI или argument недействителен, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L110368):**

  ```lm2
  document\xml\libxml2\xmlNodeGetBaseSafe(input_doc input_cur input_baseOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [tree.c:4982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4982)

  Источник: [tree.c:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4965) · [tree.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1286) · [Адаптер LMX: document.lm2:110354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110354)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ddc52ad64555798).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L117937)

  Возвращает строковое значение узла. Для текстовых узлов строковое значение представляет собой текстовое содержимое. В противном случае строковое значение представляет собой объединение строковых значений потомков узла.

  **Результат:** новая string или NULL, если argument недопустимы или memory allocation не выполнено.

  **Форма вызова [`xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L117937):**

  ```lm2
  document\xml\libxml2\xmlNodeGetContent(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки на сущности заменяются.

  Вызывающий объект должен освободить результат с помощью #xmlFree.

  </details>

  **Реализация C:** [tree.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5257)

  Источник: [tree.c:5243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5243) · [tree.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1266) · [Адаптер LMX: document.lm2:117929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_207febc115002191).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L117945)

  Найдите `xml:lang` узла.

  **Результат:** pointer на значение языка или NULL, если он не найден. Вызывающий объект должен освободить memory с помощью #xmlFree.

  **Форма вызова [`xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L117945):**

  ```lm2
  document\xml\libxml2\xmlNodeGetLang(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите значение атрибута `xml:lang` или значение, которое несет ближайший предок.

  </details>

  **Реализация C:** [tree.c:4771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4771)

  Источник: [tree.c:4760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4760) · [tree.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1276) · [Адаптер LMX: document.lm2:117929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9652c9315852e7e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L117925)

  Найдите `xml:space` узла.

  **Результат:** -1, если xml:space не наследуется, 0, если "default", 1 , если "preserve"

  **Форма вызова [`xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L117925):**

  ```lm2
  document\xml\libxml2\xmlNodeGetSpacePreserve(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите значение атрибута `xml:space` или значение, которое несет ближайший предок.

  </details>

  **Реализация C:** [tree.c:4837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4837)

  Источник: [tree.c:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4827) · [tree.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1278) · [Адаптер LMX: document.lm2:117918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117918)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b0e69b27be3bec73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L117963)

  Проверьте, является ли узел текстовым узлом.

  **Результат:** 1, если да, 0, если нет.

  **Форма вызова [`xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L117963):**

  ```lm2
  document\xml\libxml2\xmlNodeIsText(input_node)
  ```

  **Реализация C:** [tree.c:6620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6620)

  Источник: [tree.c:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6613) · [tree.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:117949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d34cc029fb98d2ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L113114)

  Установите (или сбросьте) базовый URI узла, т.е. значение атрибута `xml:base`.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L113114):**

  ```lm2
  document\xml\libxml2\xmlNodeSetBase(input_cur input_uri)
  ```

  **Реализация C:** [tree.c:4921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4921)

  Источник: [tree.c:4912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4912) · [tree.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1293) · [Адаптер LMX: document.lm2:113105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c788e92078ff3b15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L113077)

  Замените текстовое содержимое узла.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L113077):**

  ```lm2
  document\xml\libxml2\xmlNodeSetContent(input_cur input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает необработанное текстовое содержимое текста, CDATA, комментариев или узлов PI.

  Для узлов элементов и атрибутов удаляет все дочерние элементы и заменяет их путем анализа `content`, который, как ожидается, будет действительным значением атрибута XML, возможно, содержащим ссылки на символы и сущности. Синтаксические ошибки и ссылки на необъявленные сущности игнорируются молча. К сожалению, не существует API для прямой передачи необработанного контента. Неэффективным решением является экранирование содержимого с помощью #xmlEncodeSpecialChars перед его передачей. Лучший трюк — сначала очистить старое содержимое с помощью `xmlNodeSetContent(node, NULL)`, а затем вызвать `xmlNodeAddContent(node, content)`. В отличие от этой function,
  #xmlNodeAddContent принимает необработанный текст.

  </details>

  **Реализация C:** [tree.c:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5387)

  Источник: [tree.c:5365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5365) · [tree.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1252) · [Адаптер LMX: document.lm2:113060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24e421ca2ac13082).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L113152)

  См. #xmlNodeSetContent.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L113152):**

  ```lm2
  document\xml\libxml2\xmlNodeSetContentLen(input_cur input_content input_len)
  ```

  **Реализация C:** [tree.c:5400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5400)

  Источник: [tree.c:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5391) · [tree.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1255) · [Адаптер LMX: document.lm2:113132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e56e5d873457238).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L113090)

  Установите атрибут `xml:lang` узла.

  **Результат:** 0 в случае успеха, 1, если argument недействительны, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L113090):**

  ```lm2
  document\xml\libxml2\xmlNodeSetLang(input_cur input_lang)
  ```

  **Реализация C:** [tree.c:4742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4742)

  Источник: [tree.c:4733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4733) · [tree.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1280) · [Адаптер LMX: document.lm2:113081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4874c81071585da8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L113101)

  Установите (или сбросьте) имя узла.

  **Форма вызова [`xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L113101):**

  ```lm2
  document\xml\libxml2\xmlNodeSetName(input_cur input_name)
  ```

  **Реализация C:** [tree.c:4874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4874)

  Источник: [tree.c:4867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4867) · [tree.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1136) · [Адаптер LMX: document.lm2:113094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113094)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8aa0507e42beaf94).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L113012)

  Установите атрибут `xml:space` узла.

  **Результат:** 0 в случае успеха, 1, если argument недействительны, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L113012):**

  ```lm2
  document\xml\libxml2\xmlNodeSetSpacePreserve(input_cur input_val)
  ```

  **Реализация C:** [tree.c:4802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4802)

  Источник: [tree.c:4793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4793) · [tree.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1283) · [Адаптер LMX: document.lm2:113003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_983d8bc87ba74f8c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L117565)

  **Результат:** копия пути.

  **Форма вызова [`xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L117565):**

  ```lm2
  document\xml\libxml2\xmlNormalizeWindowsPath(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: это никогда не работало.

  </details>

  **Реализация C:** [xmlIO.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-620)

  Источник: [xmlIO.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-613) · [xmlIO.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:117559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0931b0b4a8b8168).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L118035)

  Удаление контента.

  **Результат:** 0 в случае успеха или -1, если атрибут не найден или argument недействительны.

  **Форма вызова [`xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L118035):**

  ```lm2
  document\xml\libxml2\xmlRemoveProp(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отсоедините и освободите атрибут, включая всех дочерних элементов.

  Обратите внимание, что это не работает для объявлений namespace.

  Атрибут должен иметь родительский pointer, отличный от NULL.

  </details>

  **Реализация C:** [tree.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1714)

  Источник: [tree.c:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1702) · [tree.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:118028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5887a685a9d9afe4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L112126)

  namespace.

  **Форма вызова [`xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L112126):**

  ```lm2
  document\xml\libxml2\xmlSearchNs(input_doc input_node input_nameSpace)
  ```

  **Реализация C:** [tree.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5743)

  Источник: [tree.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1175) · [Адаптер LMX: document.lm2:112116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112116) · [tree.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1179) · [Адаптер LMX: document.lm2:112116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d30f49e006b02e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L112112)

  **Форма вызова [`xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L112112):**

  ```lm2
  document\xml\libxml2\xmlSearchNsByHref(input_doc input_node input_href)
  ```

  **Реализация C:** [tree.c:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5892)

  Источник: [tree.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1183) · [Адаптер LMX: document.lm2:112103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b55b33478962373).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L120516)

  Обрабатывая buffer, старые видят `xmlBuf` для новых.

  **Форма вызова [`xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L120516):**

  ```lm2
  document\xml\libxml2\xmlSetBufferAllocationScheme(input_scheme)
  ```

  **Реализация C:** [buf.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-631)

  Источник: [tree.h:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1490) · [Адаптер LMX: document.lm2:120510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120510) · [tree.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1496) · [Адаптер LMX: document.lm2:120510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1823b9ed6107343a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L113307)

  Установите namespace элемента или узла атрибута. Передача namespace NULL сбрасывает namespace.

  **Форма вызова [`xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L113307):**

  ```lm2
  document\xml\libxml2\xmlSetNs(input_node input_ns)
  ```

  **Реализация C:** [tree.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-580)

  Источник: [tree.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-572) · [tree.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:113300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7edda7f0eedad58).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113350)

  Установите (или сбросьте) атрибут элемента.

  **Результат:** pointer атрибута.

  **Форма вызова [`xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113350):**

  ```lm2
  document\xml\libxml2\xmlSetNsProp(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  namespace должно находиться в scope.

  </details>

  **Реализация C:** [tree.c:6556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6556)

  Источник: [tree.c:6544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6544) · [tree.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1210) · [Адаптер LMX: document.lm2:113328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_255eeb24fa1a7c95).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L113207)

  Изменение контента.

  **Результат:** pointer атрибута.

  **Форма вызова [`xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L113207):**

  ```lm2
  document\xml\libxml2\xmlSetProp(input_node input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите (или сбросьте) атрибут элемента. Если у `name` есть префикс, будет использоваться соответствующее namespace. Это ошибка, если такой binding для префикса в области действия нет.

  </details>

  **Реализация C:** [tree.c:6516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6516)

  Источник: [tree.c:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6505) · [tree.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1202) · [Адаптер LMX: document.lm2:113188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfed8d67ea5aea2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L110129)

  Разберите полное имя XML.

  **Результат:** NULL, если имя не имеет префикса. В противном случае возвращается локальная часть, а префикс обновляется для получения префикса. И return value, и префикс должны быть освобождены вызывающей стороной.

  **Форма вызова [`xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L110129):**

  ```lm2
  document\xml\libxml2\xmlSplitQName2(input_name input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: эта function не сообщает об ошибках malloc.

  [NS 5] QName ::= (Prefix ':')? LocalPart

  [NS 6] Prefix ::= NCName

  [NS 7] LocalPart ::= NCName

  </details>

  **Реализация C:** [tree.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-220)

  Источник: [tree.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-202) · [tree.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-962) · [Адаптер LMX: document.lm2:110119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eac9586dfbb34768).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L110114)

  Разберите полное имя XML.

  **Результат:** NULL, если это не полное имя, в противном случае обновите len, указав длину префикса в byte, и верните pointer на начало имени без префикса.

  **Форма вызова [`xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L110114):**

  ```lm2
  document\xml\libxml2\xmlSplitQName3(input_name input_len)
  ```

  **Реализация C:** [tree.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-268)

  Источник: [tree.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-257) · [tree.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-965) · [Адаптер LMX: document.lm2:110104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c75fcd53c857967b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L113167)

  Соедините данную string в конце существующего содержимого узла.

  **Результат:** -1 в случае ошибки, 0 в противном случае.

  **Форма вызова [`xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L113167):**

  ```lm2
  document\xml\libxml2\xmlTextConcat(input_node input_content input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `len` равен -1, будет рассчитана длина string.

  </details>

  **Реализация C:** [tree.c:6664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6664)

  Источник: [tree.c:6652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6652) · [tree.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1162) · [Адаптер LMX: document.lm2:113156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a324026620d48ad4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L118730)

  Объедините второй текстовый узел с первым. Если `first` — это NULL, `second` , возвращается. В противном случае второй узел отключается и освобождается.

  **Результат:** первый текстовый узел дополнен или NULL в случае ошибки.

  **Форма вызова [`xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L118730):**

  ```lm2
  document\xml\libxml2\xmlTextMerge(input_first input_second)
  ```

  **Реализация C:** [tree.c:5482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5482)

  Источник: [tree.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-5472) · [tree.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1159) · [Адаптер LMX: document.lm2:118721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118721)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2da667415b690500).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113323)

  Удалить атрибут элемента.

  **Результат:** 0 в случае успеха, -1, если не найден.

  **Форма вызова [`xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113323):**

  ```lm2
  document\xml\libxml2\xmlUnsetNsProp(input_node input_ns input_name)
  ```

  **Реализация C:** [tree.c:6493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6493)

  Источник: [tree.c:6484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6484) · [tree.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1302) · [Адаптер LMX: document.lm2:113312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6345106a7104f26b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L113127)

  Удалить атрибут элемента. Это обрабатывает только атрибуты без namespace.

  **Результат:** 0 в случае успеха, -1, если не найден.

  **Форма вызова [`xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L113127):**

  ```lm2
  document\xml\libxml2\xmlUnsetProp(input_node input_name)
  ```

  **Реализация C:** [tree.c:6473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6473)

  Источник: [tree.c:6464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6464) · [tree.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1306) · [Адаптер LMX: document.lm2:113118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_125e676b0fff5e90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L107227)

  пустой элемент XML

  **Результат:** string, которая хранилась в элементе XML

  **Форма вызова [`apr_xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L107227):**

  ```lm2
  document\xml\apr_util\xml_empty_elem(input_p input_elem)
  ```

  **Реализация C:** [apr_xml.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-976)

  Источник: [apr_xml.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:107218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107218) · [apr_xml.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:107218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e46d889bb6962659).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L118135)

  Возвращает pointer на конец содержимого buffer.

  **Результат:** конец внутреннего содержимого или NULL в случае ошибки

  **Форма вызова [`xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L118135):**

  ```lm2
  document\xml\libxml2\xmlBufEnd(input_buf)
  ```

  **Реализация C:** [buf.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-377)

  Источник: [buf.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-370) · [tree.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1565) · [Адаптер LMX: document.lm2:118128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37fe281ae9d9b916).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L110824)

  Отбросить byte в начале buffer.

  **Результат:** количество удаленных byte или 0 в случае сбоя

  **Форма вызова [`xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L110824):**

  ```lm2
  document\xml\libxml2\xmlBufShrink(input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что return value отличается от #xmlBufferShrink, поскольку в случае ошибки оно возвращает 0 вместо -1, поскольку в качестве type return value используется size_t.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [buf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-245)

  Источник: [buf.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-231) · [tree.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1567) · [Адаптер LMX: document.lm2:110815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110815)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9fe41b7e9098ea75).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L118146)

  Возвращает размер содержимого buffer.

  **Результат:** размер содержимого buffer в byte

  **Форма вызова [`xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L118146):**

  ```lm2
  document\xml\libxml2\xmlBufUse(input_buf)
  ```

  **Реализация C:** [buf.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-413)

  Источник: [buf.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-406) · [tree.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1566) · [Адаптер LMX: document.lm2:118139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac33e5f686318138).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L110925)

  Добавить byte в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L110925):**

  ```lm2
  document\xml\libxml2\xmlBufferAdd(input_buf input_str input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `len` равен -1, `str` , предполагается, что он имеет нулевой вывод.

  </details>

  **Реализация C:** [buf.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-995)

  Источник: [buf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-984) · [tree.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1518) · [Адаптер LMX: document.lm2:110914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3fce3b12059354f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L110934)

  Добавлять byte в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L110934):**

  ```lm2
  document\xml\libxml2\xmlBufferAddHead(input_buf input_str input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `len` равен -1, `str` , предполагается, что он имеет нулевой вывод.

  </details>

  **Реализация C:** [buf.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1026)

  Источник: [buf.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1015) · [tree.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1522) · [Адаптер LMX: document.lm2:110914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7caff9283cb21a3f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L110838)

  Добавьте string C с нулевым завершением в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L110838):**

  ```lm2
  document\xml\libxml2\xmlBufferCCat(input_buf input_str)
  ```

  **Реализация C:** [buf.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1090)

  Источник: [buf.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1082) · [tree.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1529) · [Адаптер LMX: document.lm2:110829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fdd9f8997ebce483).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L110891)

  Добавить string с нулевым завершением в buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L110891):**

  ```lm2
  document\xml\libxml2\xmlBufferCat(input_buf input_str)
  ```

  **Реализация C:** [buf.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1078)

  Источник: [buf.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1070) · [tree.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1526) · [Адаптер LMX: document.lm2:110882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110882)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7cf899629239825b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L116978)

  Создайте buffer.

  **Результат:** новая structure.

  **Форма вызова [`xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L116978):**

  ```lm2
  document\xml\libxml2\xmlBufferCreate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начальный размер по умолчанию — 256.

  </details>

  **Реализация C:** [buf.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-654)

  Источник: [buf.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-646) · [tree.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1502) · [Адаптер LMX: document.lm2:116971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116971)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5ec3676a55289b06).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L120273)

  Создайте buffer с начальным размером.

  **Результат:** новая structure.

  **Форма вызова [`xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L120273):**

  ```lm2
  document\xml\libxml2\xmlBufferCreateSize(input_size)
  ```

  <a id="worked-capi_35caf0a3dea541df"></a>
  **Пример на LMX · `xmlBufferCreateSize`**

  Сохраним адрес, возвращённый `xmlBufferCreateSize`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlBuffer: address := document\xml\libxml2\xmlBufferCreateSize(size)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [buf.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-682)

  Источник: [buf.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-675) · [tree.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1504) · [Адаптер LMX: document.lm2:120266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_35caf0a3dea541df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L109725)

  Создайте статический buffer.

  **Результат:** новый buffer

  **Форма вызова [`xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L109725):**

  ```lm2
  document\xml\libxml2\xmlBufferCreateStatic(input_mem input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory должна иметь нулевое завершение и не изменяться в течение всего срока службы buffer. Статический buffer нельзя увеличить, изменить или отсоединить, но его можно сжать.

  </details>

  **Реализация C:** [buf.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-758)

  Источник: [buf.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-746) · [tree.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1506) · [Адаптер LMX: document.lm2:109716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109716)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_798ecfcbac03192f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L118158)

  Извлечь содержимое buffer.

  **Результат:** содержимое buffer

  **Форма вызова [`xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L118158):**

  ```lm2
  document\xml\libxml2\xmlBufferDetach(input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает содержимое buffer в виде string `xmlChar`, очищая buffer.

  Это не работает со статическими buffer, поскольку их нельзя сбросить.

  </details>

  **Реализация C:** [buf.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-724)

  Источник: [buf.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-712) · [tree.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1544) · [Адаптер LMX: document.lm2:118151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d3082f9daf68cf8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L118167)

  Очистить buffer.

  **Форма вызова [`xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L118167):**

  ```lm2
  document\xml\libxml2\xmlBufferEmpty(input_buf)
  ```

  **Реализация C:** [buf.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-808)

  Источник: [buf.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-802) · [tree.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1540) · [Адаптер LMX: document.lm2:118162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f94a80a391745223).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L118173)

  Освободите buffer.

  **Форма вызова [`xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L118173):**

  ```lm2
  document\xml\libxml2\xmlBufferFree(input_buf)
  ```

  **Реализация C:** [buf.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-790)

  Источник: [buf.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-784) · [tree.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1513) · [Адаптер LMX: document.lm2:118162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77e0e4a8d590a5da).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111114)

  Вырастить buffer.

  **Результат:** новое доступное пространство или -1 в случае ошибки

  **Форма вызова [`xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111114):**

  ```lm2
  document\xml\libxml2\xmlBufferGrow(input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [buf.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-865)

  Источник: [buf.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-855) · [tree.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1537) · [Адаптер LMX: document.lm2:111105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ca9a772d45800c93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L117390)

  Получите размер содержимого buffer.

  **Результат:** размер содержимого buffer в byte

  **Форма вызова [`xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L117390):**

  ```lm2
  document\xml\libxml2\xmlBufferLength(input_buf)
  ```

  **Реализация C:** [buf.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-953)

  Источник: [buf.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-946) · [tree.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1549) · [Адаптер LMX: document.lm2:117383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8bb7fb377a45fe1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L111135)

  Измените размер buffer до минимального размера.

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова [`xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L111135):**

  ```lm2
  document\xml\libxml2\xmlBufferResize(input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [buf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-971)

  Источник: [buf.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-961) · [tree.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1510) · [Адаптер LMX: document.lm2:111126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c4d4505d4304f7ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L111122)

  Отбросить byte в начале buffer.

  **Результат:** количество удаленных byte или -1 в случае сбоя.

  **Форма вызова [`xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L111122):**

  ```lm2
  document\xml\libxml2\xmlBufferShrink(input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [buf.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-835)

  Источник: [buf.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-825) · [tree.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1533) · [Адаптер LMX: document.lm2:111105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8100bc4227b5dd4f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L110902)

  Добавьте в buffer string `xmlChar` с нулевым завершением.

  **Форма вызова [`xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L110902):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteCHAR(input_buf input_string)
  ```

  **Реализация C:** [buf.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1101)

  Источник: [buf.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1094) · [tree.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1551) · [Адаптер LMX: document.lm2:110895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df1ac4c71d490c73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L110849)

  Добавьте string C с нулевым завершением в buffer.

  **Форма вызова [`xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L110849):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteChar(input_buf input_string)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что #xmlBufferCCat.

  </details>

  **Реализация C:** [buf.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1114)

  Источник: [buf.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1105) · [tree.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1554) · [Адаптер LMX: document.lm2:110842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af2df7785542db3f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L110909)

  Добавить string в кавычках в buffer.

  **Форма вызова [`xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L110909):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteQuotedString(input_buf input_string)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте string, заключённую в одинарные кавычки или кавычки double. Если string содержит как одинарные кавычки, так и кавычки double, кавычки double экранируются с помощью `"`.

  </details>

  **Реализация C:** [buf.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1129)

  Источник: [buf.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-1118) · [tree.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1557) · [Адаптер LMX: document.lm2:110895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33d0d91c021e0d75).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L118817)

  Интерфейсы 5 от DOM ElementTraversal, но отличаются обходом сущностей.

  **Результат:** количество дочерних элементов или 0, если argument недопустимы.

  **Форма вызова [`xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L118817):**

  ```lm2
  document\xml\libxml2\xmlChildElementCount(input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсчитайте количество дочерних узлов, которые являются элементами.

  Обратите внимание, что ссылки на сущности не раскрываются.

  </details>

  **Реализация C:** [tree.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3162)

  Источник: [tree.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3152) · [tree.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1462) · [Адаптер LMX: document.lm2:118810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f945f92604669908).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L111789)

  Создание/освобождение новых structure.

  **Результат:** pointer на новый или существующий object DTD или NULL, если argument недопустимы или memory allocation завершилось неудачно.

  **Форма вызова [`xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L111789):**

  ```lm2
  document\xml\libxml2\xmlCreateIntSubset(input_doc input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте узел DTD.

  Если документ предоставлен и у него уже есть внутреннее подмножество, существующий object DTD возвращается без создания нового object.
  Если документ не имеет внутреннего подмножества, ему будет присвоен созданный DTD.

  </details>

  **Реализация C:** [tree.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-721)

  Источник: [tree.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-705) · [tree.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-968) · [Адаптер LMX: document.lm2:111777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111777)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e9995ed59ef22fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L109193)

  ********************************************************** * Проверка процедур * * *************************************************************

  **Результат:** количество найденных ошибок

  **Форма вызова [`xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L109193):**

  ```lm2
  document\xml\libxml2\xmlDebugCheckDocument(input_output input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте документ на наличие потенциальных проблем с содержимым и выведите ошибки в `output`.

  </details>

  **Реализация C:** [debugXML.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1509)

  Источник: [debugXML.c:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1500) · [debugXML.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:109183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b97a4c3b8556d9d3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120777)

  Регистрирует callback для уничтожения узла

  **Результат:** предыдущее значение function отмены регистрации

  **Форма вызова [`xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120777):**

  ```lm2
  document\xml\libxml2\xmlDeregisterNodeDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: не используйте

  </details>

  **Реализация C:** [tree.c:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8900)

  Источник: [tree.c:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8891) · [tree.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1482) · [Адаптер LMX: document.lm2:120770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d30e1ca0408e3caf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113277)

  Скопируйте узел в другой документ.

  **Результат:** скопированный узел или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113277):**

  ```lm2
  document\xml\libxml2\xmlDocCopyNode(input_node input_doc input_recursive)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `extended` — это 0, сделайте неполную копию.

  Если `extended` — это 1, создайте глубокую копию (свойства, namespace и дочерние элементы, если применимо).

  Если `extended` — это 2, создайте неполную копию, включая свойства и namespace элементов.

  </details>

  **Реализация C:** [tree.c:4170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4170)

  Источник: [tree.c:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4153) · [tree.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1092) · [Адаптер LMX: document.lm2:113266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa3a17c9bbc8fd1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L111975)

  Скопируйте список узлов и всех дочерних узлов в новый документ.

  **Результат:** заголовок скопированного списка или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L111975):**

  ```lm2
  document\xml\libxml2\xmlDocCopyNodeList(input_doc input_node)
  ```

  **Реализация C:** [tree.c:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4185)

  Источник: [tree.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4177) · [tree.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1096) · [Адаптер LMX: document.lm2:111966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111966)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46d8362b7bc42e26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L117913)

  Получите корневой элемент документа.

  **Результат:** корневой элемент или NULL, если элемент не найден.

  **Форма вызова [`xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L117913):**

  ```lm2
  document\xml\libxml2\xmlDocGetRootElement(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ищет в дочерних элементах документа корневой элемент. Первый дочерний элемент не обязательно является корневым элементом, но также может быть DTD, комментарием или PI.

  </details>

  **Реализация C:** [tree.c:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4674)

  Источник: [tree.c:4663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4663) · [tree.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1121) · [Адаптер LMX: document.lm2:117906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efcca4a5c796efa5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L111989)

  Изменение structure.

  **Результат:** несвязанный старый корневой элемент или NULL, если в документе не было корневого элемента или не удалось выделить memory.

  **Форма вызова [`xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L111989):**

  ```lm2
  document\xml\libxml2\xmlDocSetRootElement(input_doc input_root)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `root` равен NULL, никаких действий не предпринимается. Чтобы удалить узел из документа, используйте вместо него #xmlUnlinkNode.

  Установите корневой элемент документа (`doc->children` — это список, содержащий, возможно, комментарии, PI и т. д.).

  `root` должен быть узлом элемента. Перед вставкой он отключен.

  </details>

  **Реализация C:** [tree.c:4702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4702)

  Источник: [tree.c:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4687) · [tree.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:111979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edb4b4a158c953f3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L118778)

  Найдите первый дочерний узел, который является элементом.

  **Результат:** первый элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова [`xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L118778):**

  ```lm2
  document\xml\libxml2\xmlFirstElementChild(input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что ссылки на сущности не раскрываются.

  </details>

  **Реализация C:** [tree.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3196)

  Источник: [tree.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3187) · [tree.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:118771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a85d53356e05ce59).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116774)

  Получите глобальный уровень сжатия на основе ZLIB.

  **Результат:** От 0 (без сжатия) до 9 (максимальное сжатие)

  **Форма вызова [`xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116774):**

  ```lm2
  document\xml\libxml2\xmlGetCompressMode()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlGetDocCompressMode

  </details>

  **Реализация C:** [tree.c:6713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6713)

  Источник: [tree.c:6705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6705) · [tree.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1424) · [Адаптер LMX: document.lm2:116760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d3b4bb3fcec33fc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L117891)

  Сжатие.

  **Результат:** От 0 (без сжатия) до 9 (максимальное сжатие)

  **Форма вызова [`xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L117891):**

  ```lm2
  document\xml\libxml2\xmlGetDocCompressMode(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите уровень сжатия документа на основе ZLIB.

  </details>

  **Реализация C:** [tree.c:6684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6684)

  Источник: [tree.c:6677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6677) · [tree.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1414) · [Адаптер LMX: document.lm2:117884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117884)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de56f59d945a0b40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L117902)

  Получить внутреннюю часть документа.

  **Результат:** pointer на object DTD или NULL, если он не найден.

  **Форма вызова [`xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L117902):**

  ```lm2
  document\xml\libxml2\xmlGetIntSubset(input_doc)
  ```

  **Реализация C:** [tree.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-691)

  Источник: [tree.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-684) · [tree.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-982) · [Адаптер LMX: document.lm2:117895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7abab45e48a83dc3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L117996)

  Найдите последнего дочернего элемента узла.

  **Результат:** последний дочерний элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова [`xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L117996):**

  ```lm2
  document\xml\libxml2\xmlGetLastChild(input_parent)
  ```

  **Реализация C:** [tree.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3141)

  Источник: [tree.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3134) · [tree.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1123) · [Адаптер LMX: document.lm2:117989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc5622246e128726).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L117974)

  Навигация.

  **Результат:** номер строки в случае успеха, -1 в противном случае

  **Форма вызова [`xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L117974):**

  ```lm2
  document\xml\libxml2\xmlGetLineNo(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите номер строки `node`. Попробуйте обойти ограничение на сохранение номеров строк в виде целых bit 16. Требуется установка xmlParserOption
  XML_PARSE_BIG_LINES  при синтаксическом анализе.

  </details>

  **Реализация C:** [tree.c:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4445)

  Источник: [tree.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4436) · [tree.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:117967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ac751e8234a0dff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L117956)

  Проверяет, является ли этот узел пустым или текстовым узлом, содержащим только пробелы.

  **Результат:** 1, если да, 0, если нет.

  **Форма вызова [`xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L117956):**

  ```lm2
  document\xml\libxml2\xmlIsBlankNode(input_node)
  ```

  **Реализация C:** [tree.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6635)

  Источник: [tree.c:6627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6627) · [tree.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1127) · [Адаптер LMX: document.lm2:117949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7359481f57609280).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L117773)

  XHTML

  **Результат:** 1, если истинно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L117773):**

  ```lm2
  document\xml\libxml2\xmlIsXHTML(input_systemID input_publicID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попробуйте выяснить, соответствует ли документ XHTML DTD.

  </details>

  **Реализация C:** [tree.c:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8851)

  Источник: [tree.c:8843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8843) · [tree.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1407) · [Адаптер LMX: document.lm2:117765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ce1d550483d97bfb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L118785)

  Найдите последний дочерний узел, который является элементом.

  **Результат:** последний элемент или NULL, если у родителя нет дочерних элементов.

  **Форма вызова [`xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L118785):**

  ```lm2
  document\xml\libxml2\xmlLastElementChild(input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что ссылки на сущности не раскрываются.

  </details>

  **Реализация C:** [tree.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3229)

  Источник: [tree.c:3220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3220) · [tree.h:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1473) · [Адаптер LMX: document.lm2:118771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fcd0b9f31fb59b31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L118513)

  operator связи

  **Результат:** pointer на данные, на которые есть ссылка по этой ссылке

  **Форма вызова [`xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L118513):**

  ```lm2
  document\xml\libxml2\xmlLinkGetData(input_lk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. Возврат.

  </details>

  **Реализация C:** [list.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-545)

  Источник: [list.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-538) · [list.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:118506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25ba63f15b6abe4b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L112872)

  Вставьте данные в упорядоченный список в конце для этого значения.

  **Результат:** 0 в случае успеха, 1 в случае неудачи.

  **Форма вызова [`xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L112872):**

  ```lm2
  document\xml\libxml2\xmlListAppend(input_l input_data)
  ```

  **Реализация C:** [list.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-278)

  Источник: [list.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-271) · [list.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9c1511116b8a62a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L118581)

  Удалить все данные в списке

  **Форма вызова [`xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L118581):**

  ```lm2
  document\xml\libxml2\xmlListClear(input_l)
  ```

  **Реализация C:** [list.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-384)

  Источник: [list.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-378) · [list.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e517b3bfd524ba4b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L118526)

  Переместить все элементы из старого списка в новый список

  **Результат:** 0 в случае успеха 1 в случае ошибки

  **Форма вызова [`xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L118526):**

  ```lm2
  document\xml\libxml2\xmlListCopy(input_cur input_old)
  ```

  **Реализация C:** [list.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-694)

  Источник: [list.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-686) · [list.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:118518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2915a8b2e0be1ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L116700)

  Создание/Удаление

  **Результат:** новый список или NULL в случае ошибки

  **Форма вызова [`xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L116700):**

  ```lm2
  document\xml\libxml2\xmlListCreate(input_deallocator input_compare)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать новый список

  </details>

  **Реализация C:** [list.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-175)

  Источник: [list.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-167) · [list.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:116691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b1cdb64d6e074ee3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L118587)

  Удаляет список и связанные с ним данные

  **Форма вызова [`xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L118587):**

  ```lm2
  document\xml\libxml2\xmlListDelete(input_l)
  ```

  **Реализация C:** [list.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-302)

  Источник: [list.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-297) · [list.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ddf02709b68228b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L118622)

  Дублировать список

  **Результат:** новая копия списка или NULL в случае ошибки

  **Форма вызова [`xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L118622):**

  ```lm2
  document\xml\libxml2\xmlListDup(input_old)
  ```

  **Реализация C:** [list.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-666)

  Источник: [list.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-659) · [list.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:118615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b05e23c503bb82f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L118547)

  Список пуст?

  **Результат:** 1, если список пуст, 0, если не пуст, и -1 в случае ошибки.

  **Форма вызова [`xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L118547):**

  ```lm2
  document\xml\libxml2\xmlListEmpty(input_l)
  ```

  **Реализация C:** [list.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-406)

  Источник: [list.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-399) · [list.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:118540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a928c05878d4772).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L118565)

  Получить последний элемент в списке

  **Результат:** последний элемент в списке или NULL

  **Форма вызова [`xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L118565):**

  ```lm2
  document\xml\libxml2\xmlListEnd(input_l)
  ```

  **Реализация C:** [list.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-434)

  Источник: [list.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-427) · [list.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:118558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118558)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44f8253e70013515).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L118572)

  Получить первый элемент в списке

  **Результат:** первый элемент в списке или NULL

  **Форма вызова [`xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L118572):**

  ```lm2
  document\xml\libxml2\xmlListFront(input_l)
  ```

  **Реализация C:** [list.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-420)

  Источник: [list.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-413) · [list.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:118558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118558)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8a2bca09bc70f6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L118536)

  включить все элементы второго списка в первый и очистить второй список

  **Форма вызова [`xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L118536):**

  ```lm2
  document\xml\libxml2\xmlListMerge(input_l1 input_l2)
  ```

  **Реализация C:** [list.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-653)

  Источник: [list.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-645) · [list.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:118530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa0c8dcd62ab022b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L118593)

  Удаляет последний элемент в списке

  **Форма вызова [`xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L118593):**

  ```lm2
  document\xml\libxml2\xmlListPopBack(input_l)
  ```

  **Реализация C:** [list.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-478)

  Источник: [list.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-472) · [list.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bb4819c59764b94).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L118599)

  Удаляет первый элемент в списке

  **Форма вызова [`xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L118599):**

  ```lm2
  document\xml\libxml2\xmlListPopFront(input_l)
  ```

  **Реализация C:** [list.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-466)

  Источник: [list.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-460) · [list.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1d151ff89bdc870e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L112888)

  добавить новые данные в конец списка

  **Результат:** 1 в случае успеха, 0 в противном случае.

  **Форма вызова [`xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L112888):**

  ```lm2
  document\xml\libxml2\xmlListPushBack(input_l input_data)
  ```

  **Реализация C:** [list.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-519)

  Источник: [list.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-511) · [list.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d66b6b366bd8ac57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L112896)

  добавить новые данные в начало списка

  **Результат:** 1 в случае успеха, 0 в противном случае.

  **Форма вызова [`xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L112896):**

  ```lm2
  document\xml\libxml2\xmlListPushFront(input_l input_data)
  ```

  **Реализация C:** [list.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-492)

  Источник: [list.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-484) · [list.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53fe4fdaf0d80857).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L112904)

  Удалить все instance, связанные с данными в списке.

  **Результат:** номер освобождения или 0, если не найден

  **Форма вызова [`xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L112904):**

  ```lm2
  document\xml\libxml2\xmlListRemoveAll(input_l input_data)
  ```

  **Реализация C:** [list.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-366)

  Источник: [list.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-358) · [list.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9964e6832b790735).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L112912)

  Удалить первый instance, связанный с данными в списке.

  **Результат:** 1, если произошло освобождение, или 0, если не найдено.

  **Форма вызова [`xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L112912):**

  ```lm2
  document\xml\libxml2\xmlListRemoveFirst(input_l input_data)
  ```

  **Реализация C:** [list.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-320)

  Источник: [list.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-312) · [list.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_07fa8117a66ff0ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L112920)

  Удалить последний instance, связанный с данными в списке.

  **Результат:** 1, если произошло освобождение, или 0, если не найдено.

  **Форма вызова [`xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L112920):**

  ```lm2
  document\xml\libxml2\xmlListRemoveLast(input_l input_data)
  ```

  **Реализация C:** [list.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-343)

  Источник: [list.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-335) · [list.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112863)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aff2217952b0ae4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L118605)

  Продвинутые operator

  **Форма вызова [`xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L118605):**

  ```lm2
  document\xml\libxml2\xmlListReverse(input_l)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инвертировать порядок элементов в списке

  </details>

  **Реализация C:** [list.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-558)

  Источник: [list.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-552) · [list.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3d0263c692fface).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L112933)

  Найдите в списке в обратном порядке существующее значение `data`.

  **Результат:** значение, связанное с `data` или NULL в случае ошибки

  **Форма вызова [`xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L112933):**

  ```lm2
  document\xml\libxml2\xmlListReverseSearch(input_l input_data)
  ```

  **Реализация C:** [list.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-232)

  Источник: [list.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-224) · [list.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:112924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_84c5fd96decfcd75).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L112955)

  Пройдитесь по всему элементу списка в обратном порядке и примените к нему function walker.

  **Форма вызова [`xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L112955):**

  ```lm2
  document\xml\libxml2\xmlListReverseWalk(input_l input_walker input_user)
  ```

  **Реализация C:** [list.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-634)

  Источник: [list.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-625) · [list.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:112946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bebdd7bae9e56a3d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L112941)

  Основные operator

  **Результат:** значение, связанное с `data` или NULL в случае ошибки

  **Форма вызова [`xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L112941):**

  ```lm2
  document\xml\libxml2\xmlListSearch(input_l input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите в списке существующее значение `data`.

  </details>

  **Реализация C:** [list.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-213)

  Источник: [list.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-205) · [list.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:112924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e62dc7e33ef2e39).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L118554)

  Получить количество элементов в списке

  **Результат:** количество элементов в списке или -1 в случае ошибки

  **Форма вызова [`xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L118554):**

  ```lm2
  document\xml\libxml2\xmlListSize(input_l)
  ```

  **Реализация C:** [list.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-448)

  Источник: [list.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-441) · [list.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:118540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e298523fd350acf0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L118611)

  Сортировка всех элементов в списке

  **Форма вызова [`xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L118611):**

  ```lm2
  document\xml\libxml2\xmlListSort(input_l)
  ```

  **Реализация C:** [list.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-582)

  Источник: [list.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-576) · [list.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5071cd40d29234a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L112963)

  Пройдитесь по всему элементу первого от первого до последнего и примените к нему function walker

  **Форма вызова [`xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L112963):**

  ```lm2
  document\xml\libxml2\xmlListWalk(input_l input_walker input_user)
  ```

  **Реализация C:** [list.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-614)

  Источник: [list.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=ru#line-605) · [list.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:112946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f889536a71a16cb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118748)

  Найдите ближайшего следующего родственного элемента, который является элементом.

  **Результат:** родственный или NULL, если родственный брат не найден.

  **Форма вызова [`xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118748):**

  ```lm2
  document\xml\libxml2\xmlNextElementSibling(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что ссылки на сущности не раскрываются.

  </details>

  **Реализация C:** [tree.c:3296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3296)

  Источник: [tree.c:3287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3287) · [tree.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1469) · [Адаптер LMX: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11d076afb9fd2934).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L110479)

  Найдите значение атрибута элемента.

  **Результат:** 0 в случае успеха, 1, если атрибут не найден, -1, если memory allocation не удалось.

  **Форма вызова [`xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L110479):**

  ```lm2
  document\xml\libxml2\xmlNodeGetAttrValue(input_node input_name input_nsUri input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут должен соответствовать указанному namespace. namespace NULL означает, что атрибут не должен иметь namespace.

  Сущности подменяются. Возвращаемое значение должно быть освобождено вызывающей стороной.

  с: 2.13.0

  </details>

  **Реализация C:** [tree.c:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6355)

  Источник: [tree.c:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6336) · [tree.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:110467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110467)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58a3c5d2c8e46b7b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L110334)

  **Форма вызова [`xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L110334):**

  ```lm2
  document\xml\libxml2\xmlNodeListGetRawString(input_doc input_list input_inLine)
  ```

  **Реализация C:** [tree.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1413)

  Источник: [tree.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1248) · [Адаптер LMX: document.lm2:110324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1b99f6d78876c52c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L111831)

  Сериализует дочерние элементы атрибутов (текстовые узлы и узлы ссылок на сущности) в string.

  **Результат:** string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L111831):**

  ```lm2
  document\xml\libxml2\xmlNodeListGetString(input_doc input_list input_inLine)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `inLine` имеет значение true, ссылки на сущности будут заменены.
  В противном случае ссылки на объекты будут сохранены, а специальные символы, такие как `&`, а также символы, отличные от ASCII, будут экранированы. См.
  #xmlEncodeEntitiesReentrant для подробностей. Если `list` является дочерним элементом атрибута, применяются правила экранирования.

  Альтернативный вариант см. #xmlNodeListGetRawString.

  </details>

  **Реализация C:** [tree.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1373)

  Источник: [tree.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1355) · [tree.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1244) · [Адаптер LMX: document.lm2:111820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2c0f8e199313aa7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118755)

  Найдите ближайшего предыдущего брата, который является элементом.

  **Результат:** родственный или NULL, если родственный брат не найден.

  **Форма вызова [`xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118755):**

  ```lm2
  document\xml\libxml2\xmlPreviousElementSibling(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что ссылки на сущности не раскрываются.

  </details>

  **Реализация C:** [tree.c:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3262)

  Источник: [tree.c:3253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-3253) · [tree.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1475) · [Адаптер LMX: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05f5caae212c3efe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121632)

  Регистрирует callback для создания узла

  **Результат:** старое значение function регистрации

  **Форма вызова [`xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121632):**

  ```lm2
  document\xml\libxml2\xmlRegisterNodeDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: не используйте

  </details>

  **Реализация C:** [tree.c:8882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8882)

  Источник: [tree.c:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-8873) · [tree.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1479) · [Адаптер LMX: document.lm2:121625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c320ab06c29508f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L108152)

  Установите глобальный уровень сжатия на основе ZLIB.

  **Форма вызова [`xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L108152):**

  ```lm2
  document\xml\libxml2\xmlSetCompressMode(input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlSetDocCompressMode

  Правильные значения: от 0 (без сжатия) до 9 (максимальное сжатие).

  </details>

  **Реализация C:** [tree.c:6728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6728)

  Источник: [tree.c:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6718) · [tree.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1427) · [Адаптер LMX: document.lm2:108146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_758a2676e851b5fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L111519)

  Установите уровень сжатия документа на основе ZLIB.

  **Форма вызова [`xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L111519):**

  ```lm2
  document\xml\libxml2\xmlSetDocCompressMode(input_doc input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правильные значения: от 0 (без сжатия) до 9 (максимальное сжатие).

  </details>

  **Реализация C:** [tree.c:6698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6698)

  Источник: [tree.c:6689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6689) · [tree.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1420) · [Адаптер LMX: document.lm2:111512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c5b10f7c878c64a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120784)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120784):**

  ```lm2
  document\xml\libxml2\xmlThrDefDeregisterNodeDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта функция будет удалена.

  </details>

  **Реализация C:** [globals.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1093)

  Источник: [globals.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1084) · [tree.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1488) · [Адаптер LMX: document.lm2:120770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_902b576e1bd8f084).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121639)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121639):**

  ```lm2
  document\xml\libxml2\xmlThrDefRegisterNodeDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта функция будет удалена.

  </details>

  **Реализация C:** [globals.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1070)

  Источник: [globals.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1061) · [tree.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1485) · [Адаптер LMX: document.lm2:121625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d236397b0d879e62).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
