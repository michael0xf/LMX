# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L24451) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L25946)

  **Форма вызова [`dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L25946):**

  ```lm2
  document\dom\libdom\dom_node_append_child(input_node input_new_child input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_571e8ede95aa0197).

- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L25856)

  **Форма вызова [`dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L25856):**

  ```lm2
  document\dom\libdom\dom_node_clone_node(input_node input_deep input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:389](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b36efe0bf5e2dcb2).

- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L25868)

  **Форма вызова [`dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L25868):**

  ```lm2
  document\dom\libdom\dom_node_get_attributes(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:310](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d040cdf9138fd55).

- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L26188)

  **Форма вызова [`dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L26188):**

  ```lm2
  document\dom\libdom\dom_node_get_base(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_57e039b328d099c5).

- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L25985)

  **Форма вызова [`dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L25985):**

  ```lm2
  document\dom\libdom\dom_node_get_child_nodes(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:260](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_080387c3722b13e5).

- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26035)

  **Форма вызова [`dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26035):**

  ```lm2
  document\dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:548](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa8f78be67036c4d).

- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L26152)

  **Форма вызова [`dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L26152):**

  ```lm2
  document\dom\libdom\dom_node_get_first_child(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:269](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cb5052cd6af8d82).

- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L26158)

  **Форма вызова [`dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L26158):**

  ```lm2
  document\dom\libdom\dom_node_get_last_child(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ab493a2295c1daad).

- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L26194)

  **Форма вызова [`dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L26194):**

  ```lm2
  document\dom\libdom\dom_node_get_local_name(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:441](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b6d881c26fa5589).

- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L26200)

  **Форма вызова [`dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L26200):**

  ```lm2
  document\dom\libdom\dom_node_get_namespace(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:417](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e71047728b35284c).

- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L26164)

  **Форма вызова [`dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L26164):**

  ```lm2
  document\dom\libdom\dom_node_get_next_sibling(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_093a9868c9a72bb2).

- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L26207)

  Все остальное виртуально.

  **Форма вызова [`dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L26207):**

  ```lm2
  document\dom\libdom\dom_node_get_node_name(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:213](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L213) · [node.h:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_210eafb45f91a1c5).

- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L26092)

  **Форма вызова [`dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L26092):**

  ```lm2
  document\dom\libdom\dom_node_get_node_type(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73715297532b9ccf).

- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L26213)

  **Форма вызова [`dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L26213):**

  ```lm2
  document\dom\libdom\dom_node_get_node_value(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa3cabe12f7f5788).

- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26170)

  **Форма вызова [`dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26170):**

  ```lm2
  document\dom\libdom\dom_node_get_parent_node(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:250](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a25f8615153a5fe).

- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L26219)

  **Форма вызова [`dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L26219):**

  ```lm2
  document\dom\libdom\dom_node_get_prefix(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:425](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1ee5cc551640cbcc).

- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L26176)

  **Форма вызова [`dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L26176):**

  ```lm2
  document\dom\libdom\dom_node_get_previous_sibling(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:289](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8d9980dde4276ee).

- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L26225)

  **Форма вызова [`dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L26225):**

  ```lm2
  document\dom\libdom\dom_node_get_text_content(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:479](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8c3e80beea1d95b).

- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L24729)

  **Форма вызова [`dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L24729):**

  ```lm2
  document\dom\libdom\dom_node_get_user_data(input_node input_key input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:570](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0693377e376b43fe).

- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L25997)

  **Форма вызова [`dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L25997):**

  ```lm2
  document\dom\libdom\dom_node_has_attributes(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:449](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c606949e6cd29336).

- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L26003)

  **Форма вызова [`dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L26003):**

  ```lm2
  document\dom\libdom\dom_node_has_child_nodes(input_node input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:380](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08e217eec0ca2921).

- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L25932)

  **Форма вызова [`dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L25932):**

  ```lm2
  document\dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:328](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38b714e2c2f613c0).

- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L26140)

  **Форма вызова [`dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L26140):**

  ```lm2
  document\dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:517](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6256046e78004e45).

- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L25894)

  **Форма вызова [`dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L25894):**

  ```lm2
  document\dom\libdom\dom_node_is_equal(input_node input_other input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:537](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9d2b6275dd0e2497).

- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L25901)

  **Форма вызова [`dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L25901):**

  ```lm2
  document\dom\libdom\dom_node_is_same(input_node input_other input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:497](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b39dfce6d99f001d).

- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L26019)

  **Форма вызова [`dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L26019):**

  ```lm2
  document\dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2c168c97ae03f719).

- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L26062)

  **Форма вызова [`dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L26062):**

  ```lm2
  document\dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:528](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a94184cedc083eb4).

- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L26049)

  **Форма вызова [`dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L26049):**

  ```lm2
  document\dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:508](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1b974f96c24c5b2f).

- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L24545)

  **Форма вызова [`dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L24545):**

  ```lm2
  document\dom\libdom\dom_node_normalize(input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2fbd6617412bfa2e).

- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L33719)

  method ref/unref определяют

  **Форма вызова [`dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L33719):**

  ```lm2
  document\dom\libdom\dom_node_ref(input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:176](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L176) · [node.h:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_823b3836420dc3d7).

- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L25959)

  **Форма вызова [`dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L25959):**

  ```lm2
  document\dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e327571e16c6d6).

- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L25917)

  **Форма вызова [`dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L25917):**

  ```lm2
  document\dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:342](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e02c5e957c94f6c1).

- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L26126)

  **Форма вызова [`dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L26126):**

  ```lm2
  document\dom\libdom\dom_node_set_node_value(input_node input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88cb3652d4196b50).

- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L26115)

  **Форма вызова [`dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L26115):**

  ```lm2
  document\dom\libdom\dom_node_set_prefix(input_node input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fdd8d890e9ca551b).

- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L26104)

  **Форма вызова [`dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L26104):**

  ```lm2
  document\dom\libdom\dom_node_set_text_content(input_node input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:488](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55e6c234f11bfffb).

- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L26080)

  **Форма вызова [`dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L26080):**

  ```lm2
  document\dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:558](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97fea49bd15a7131).

- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L33728)

  **Форма вызова [`dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L33728):**

  ```lm2
  document\dom\libdom\dom_node_try_destroy(input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ade14346b2c68f1a).

- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L33736)

  **Форма вызова [`dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L33736):**

  ```lm2
  document\dom\libdom\dom_node_unref(input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [node.h:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38cef618b3afd847).

- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L26237)

  **Форма вызова [`dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L26237):**

  ```lm2
  document\dom\libdom\dom_nodelist_get_length(input_list input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nodelist.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b5511ea8dacd187f).

- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L24554)

  **Форма вызова [`dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L24554):**

  ```lm2
  document\dom\libdom\dom_nodelist_ref(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nodelist.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4acd69265d3223a8).

- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L24559)

  **Форма вызова [`dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L24559):**

  ```lm2
  document\dom\libdom\dom_nodelist_unref(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nodelist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa536c721f5306ff).

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L24770)

  **Форма вызова [`dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L24770):**

  ```lm2
  document\dom\libdom\dom_attr_get_owner_element(input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [attr.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c3e374991e68880).

- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L25570)

  **Форма вызова [`dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L25570):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute(input_element input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63b27f49a256f409).

- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25469)

  **Форма вызова [`dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25469):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_506af204a507df65).

- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L25513)

  **Форма вызова [`dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L25513):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:224](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a779cd9203e83f6d).

- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25455)

  **Форма вызова [`dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25455):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb9371a2e72ae775).

- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L25658)

  **Форма вызова [`dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L25658):**

  ```lm2
  document\dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:327](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97674c07cd1f7721).

- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25439)

  **Форма вызова [`dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25439):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:174](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7d4e7f1bedd051d).

- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L25602)

  **Форма вызова [`dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L25602):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:249](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_178471c2c100863d).

- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L25425)

  **Форма вызова [`dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L25425):**

  ```lm2
  document\dom\libdom\dom_element_get_schema_type_info(input_element input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:282](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55fff20364cef41d).

- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25670)

  **Форма вызова [`dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L25670):**

  ```lm2
  document\dom\libdom\dom_element_get_tag_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f891be09c8fdb3a9).

- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L25497)

  **Форма вызова [`dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L25497):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute(input_element input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:261](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1e133bc47d52fd59).

- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25586)

  **Форма вызова [`dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25586):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:271](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a1592bf093689cb).

- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L25483)

  **Форма вызова [`dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L25483):**

  ```lm2
  document\dom\libdom\dom_element_has_class(input_element input_name input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6bc549fae862c4b).

- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26511)

  function для реализации некоторых callback выбора libcss. Обратите внимание, что они не принимают ссылку на возвращаемый элемент, поэтому они называются UNSAFE, если вам требуется, чтобы возвращаемый элемент продолжал существовать после следующего раза, когда DOM получит возможность измениться.

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26511):**

  ```lm2
  document\dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.c:1232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1232) · [element.h:349](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fab0ecfb28b3dca3).

- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26526)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26526):**

  ```lm2
  document\dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.c:1264](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1264) · [element.h:355](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_777111b93bb54270).

- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26540)

  Получить именованный родительский узел

  **Результат:** DOM_NO_ERR.

  **Форма вызова [`dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26540):**

  ```lm2
  document\dom\libdom\dom_element_parent_node(input_element input_parent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.c:1296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1296) · [element.h:357](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33c5b23bb0129325).

- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L25614)

  **Форма вызова [`dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L25614):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ad16409dcfd34ee).

- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25399)

  **Форма вызова [`dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25399):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_77a855e42aa6513a).

- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25556)

  **Форма вызова [`dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25556):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:211](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4610e6cd31d21006).

- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L25543)

  **Форма вызова [`dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L25543):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute(input_element input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d065530cba1f768).

- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25406)

  **Форма вызова [`dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25406):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4802ee0d0c1a0a1).

- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L25413)

  **Форма вызова [`dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L25413):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d754cc492c3e88c7).

- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25644)

  **Форма вызова [`dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25644):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1b23f59e8844280).

- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L25628)

  **Форма вызова [`dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L25628):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:292](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85765c2336835ef0).

- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25385)

  **Форма вызова [`dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L25385):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be09fde8d9fc661d).

- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25529)

  **Форма вызова [`dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L25529):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [element.h:303](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31ec81eed244b2f3).

- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L25842)

  **Форма вызова [`dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L25842):**

  ```lm2
  document\dom\libdom\dom_namednodemap_get_length(input_map input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [namednodemap.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a47c62e8957481e9).

- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L24530)

  **Форма вызова [`dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L24530):**

  ```lm2
  document\dom\libdom\dom_namednodemap_ref(input_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [namednodemap.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67b8bb3e99d85297).

- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L24535)

  **Форма вызова [`dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L24535):**

  ```lm2
  document\dom\libdom\dom_namednodemap_unref(input_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [namednodemap.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7ff4f9866357609).

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L24914)

  **Форма вызова [`dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L24914):**

  ```lm2
  document\dom\libdom\dom_characterdata_append_data(input_cdata input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1d6d073720039507).

- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L24860)

  **Форма вызова [`dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L24860):**

  ```lm2
  document\dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_94f5e5c5ccb9a247).

- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L24902)

  **Форма вызова [`dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L24902):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_data(input_cdata input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0af4432eb7753e86).

- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L24932)

  **Форма вызова [`dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L24932):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_length(input_cdata input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1194f2b573e84593).

- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L24890)

  **Форма вызова [`dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L24890):**

  ```lm2
  document\dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d64ac7982c61ce89).

- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L24876)

  **Форма вызова [`dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L24876):**

  ```lm2
  document\dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f46d35ec78ba941).

- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L24920)

  **Форма вызова [`dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L24920):**

  ```lm2
  document\dom\libdom\dom_characterdata_set_data(input_cdata input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e0c709e54be2d98).

- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L24846)

  **Форма вызова [`dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L24846):**

  ```lm2
  document\dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [characterdata.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5678a36a5da6eeb7).

- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L26263)

  **Форма вызова [`dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L26263):**

  ```lm2
  document\dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [text.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3f378121215aeb05).

- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L26289)

  **Форма вызова [`dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L26289):**

  ```lm2
  document\dom\libdom\dom_text_get_whole_text(input_text input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [text.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c86af1b45672283).

- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L26277)

  **Форма вызова [`dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L26277):**

  ```lm2
  document\dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [text.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8d42cd875f5abd9).

- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L26251)

  **Форма вызова [`dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L26251):**

  ```lm2
  document\dom\libdom\dom_text_split_text(input_text input_offset input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [text.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d04e245d860c7aed).

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27416)

  **Форма вызова [`dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27416):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0edc7dc2d3bcf1a1).

- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27427)

  **Форма вызова [`dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27427):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_07d69b9359414724).

- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27404)

  Получить свойство ширины

  **Форма вызова [`dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27404):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L87) · [html_basefont_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4bb710229128f42f).

- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27380)

  **Форма вызова [`dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27380):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0a9aa90cf2bd5587).

- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27391)

  **Форма вызова [`dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27391):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_74f486afd300f24d).

- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27368)

  Установите свойство ширины

  **Форма вызова [`dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27368):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_basefont_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L99) · [html_basefont_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4f78f3014bcacf6b).

- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27585)

  **Форма вызова [`dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27585):**

  ```lm2
  document\dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_br_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52f2fff9419da087).

- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27573)

  **Форма вызова [`dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27573):**

  ```lm2
  document\dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_br_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a59a8367e7a42c29).

- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27763)

  **Форма вызова [`dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27763):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_canvas_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7506bc762961fdf0).

- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27775)

  API function

  **Форма вызова [`dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27775):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_canvas_element.c:148](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_canvas_element.c#L148) · [html_canvas_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3bdd9f33eab8b617).

- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27740)

  **Форма вызова [`dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27740):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_canvas_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43cb1eeaa0103340).

- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27751)

  **Форма вызова [`dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27751):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_canvas_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1262434212fc57ac).

- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L27849)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L27849):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_directory_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L87) · [html_directory_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30bb81c92eebf48d).

- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L27835)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L27835):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_directory_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L101) · [html_directory_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0541ef510d5f5a79).

- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27873)

  **Форма вызова [`dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27873):**

  ```lm2
  document\dom\libdom\dom_html_div_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_div_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1034ffc9327b81f8).

- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27861)

  **Форма вызова [`dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27861):**

  ```lm2
  document\dom\libdom\dom_html_div_element_set_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_div_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b573cc7c1b2bf65).

- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L27901)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L27901):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_dlist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L87) · [html_dlist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7734260b7dfbc7c7).

- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L27887)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L27887):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_dlist_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L101) · [html_dlist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0571ac96515a62ae).

- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28131)

  **Форма вызова [`dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28131):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_color(input_ele input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ccd0616aff9f3258).

- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28142)

  **Форма вызова [`dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28142):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_face(input_ele input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d14c0149a7e3d9b).

- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28153)

  **Форма вызова [`dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28153):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_size(input_ele input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c6615621f33c405b).

- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28097)

  **Форма вызова [`dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28097):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_color(input_ele input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e47ac0d09da1a4d7).

- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28108)

  **Форма вызова [`dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28108):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_face(input_ele input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8f7589cf5ffd6df).

- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28119)

  **Форма вызова [`dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28119):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_size(input_ele input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_font_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d3a50cd451e126ca).

- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28559)

  **Форма вызова [`dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28559):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_heading_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d1656782be4e8c1).

- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28547)

  **Форма вызова [`dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28547):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_set_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_heading_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a7a6024aa0629e6).

- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28644)

  **Форма вызова [`dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28644):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1abaed40a53ea318).

- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28587)

  Получите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28587):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L87) · [html_hr_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2bff823caddce32d).

- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28655)

  **Форма вызова [`dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28655):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_size(input_element input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ec9ee0c6585beed3).

- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28633)

  **Форма вызова [`dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28633):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12ea7eb98d1cfbc2).

- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28621)

  **Форма вызова [`dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28621):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6f954e5e74ae7a70).

- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28573)

  Установите свойство no_shade.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28573):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L101) · [html_hr_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c9827d1b750fce76).

- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28599)

  **Форма вызова [`dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28599):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b2d5728f392a516).

- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28610)

  **Форма вызова [`dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28610):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_hr_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a84edb39711baccc).

- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29606)

  **Форма вызова [`dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29606):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_isindex_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9293c2578e0adf88).

- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29594)

  **Форма вызова [`dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29594):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_isindex_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f515a745ad74de).

- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29715)

  **Форма вызова [`dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29715):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_legend_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b409000bba9f9df5).

- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29726)

  **Форма вызова [`dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29726):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_legend_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e46ffbce9863e02a).

- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29689)

  **Форма вызова [`dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29689):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_legend_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70b2d557b411a381).

- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29678)

  **Форма вызова [`dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29678):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_legend_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d3b3942eee1b96).

- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29776)

  **Форма вызова [`dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29776):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_li_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb6078bd07e44dbf).

- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29752)

  Получить значение свойства

  **Форма вызова [`dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29752):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_li_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L87) · [html_li_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0521480ab0582fd7).

- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L29764)

  **Форма вызова [`dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L29764):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_li_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cab307926b1f108).

- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29739)

  Установите значение свойства

  **Форма вызова [`dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29739):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_li_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L99) · [html_li_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c1556691d23648a).

- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30048)

  Получите компактное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30048):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_menu_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L87) · [html_menu_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_31025f73f526ada3).

- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30034)

  Установите свойство компактности

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30034):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_menu_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L101) · [html_menu_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6b3e802bbe7b39a0).

- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30173)

  **Форма вызова [`dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30173):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_mod_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_83bb31acadd4ec2f).

- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30184)

  **Форма вызова [`dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30184):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_mod_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e19d3891d29e9588).

- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30150)

  **Форма вызова [`dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30150):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_mod_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b25532eca33301d4).

- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30161)

  **Форма вызова [`dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30161):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_mod_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c34e5c5b5f949d95).

- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30627)

  Получите компактное свойство

  **Форма вызова [`dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30627):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L87) · [html_olist_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_627845216757a3d8).

- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30640)

  Начало Недвижимость

  **Форма вызова [`dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30640):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.c:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L111) · [html_olist_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a36ed829811be4).

- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30664)

  **Форма вызова [`dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30664):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_84c97fa240693846).

- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30601)

  Установите компактное свойство

  **Форма вызова [`dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30601):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L99) · [html_olist_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8608881e7ec0779b).

- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30614)

  Установите начальное свойство

  **Форма вызова [`dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30614):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L123) · [html_olist_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8edcbe65c25e0f9e).

- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30652)

  **Форма вызова [`dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30652):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_olist_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_56028b3332958680).

- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30692)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30692):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_opt_group_element.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L90) · [html_opt_group_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2809e42120f79bc3).

- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L30716)

  **Форма вызова [`dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L30716):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_opt_group_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d80d1b6826934ae).

- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30678)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30678):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_opt_group_element.c:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L104) · [html_opt_group_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_711d37fbaef524e9).

- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30704)

  **Форма вызова [`dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30704):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_opt_group_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0900db0ebfb5e66d).

- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30974)

  **Форма вызова [`dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30974):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_paragraph_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d331d9a9e74d1387).

- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30962)

  **Форма вызова [`dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30962):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_paragraph_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24853993c2922203).

- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31090)

  Получить свойство ширины

  **Форма вызова [`dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31090):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_get_width(input_element input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_pre_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L87) · [html_pre_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_59e9bc499e30e9f1).

- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31077)

  Установите свойство ширины

  **Форма вызова [`dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31077):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_set_width(input_element input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_pre_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L99) · [html_pre_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e8e71714324d2a8).

- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31114)

  **Форма вызова [`dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31114):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_quote_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf03b70c1c4007fe).

- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31102)

  **Форма вызова [`dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31102):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_quote_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2e34944334faae38).

- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33175)

  Получите компактное свойство

  **Форма вызова [`dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33175):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_ulist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L87) · [html_ulist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5a21269799c0bc0f).

- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33199)

  **Форма вызова [`dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33199):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_ulist_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b4dad24fbf5bdd1).

- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33162)

  Установите компактное свойство

  **Форма вызова [`dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33162):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_ulist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L99) · [html_ulist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_421dbc6c33a34347).

- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33187)

  **Форма вызова [`dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33187):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [html_ulist_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_99a536cc6e6a2cc9).

- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L24607)

  Пройдите по поддереву DOM.

  **Результат:** false для досрочного прекращения ходьбы, в противном случае — true.

  **Форма вызова [`libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L24607):**

  ```lm2
  document\dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [walk.c:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/walk.c#L49) · [walk.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40613bca4daeaf).

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
