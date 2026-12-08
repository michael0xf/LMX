# Формы и элементы ввода

Формы и элементы ввода — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26473) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-forms"></a>
## Формы и элементы ввода

Элементы формы хранят значение, состояние выбора и доступность. Input, select, textarea и button имеют собственные наборы свойств; get читает свойство, set изменяет его.

### Формы и их параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `col`, `len` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29388)

  **Форма вызова [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29388):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf7f068a88a7bdf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29399)

  **Форма вызова [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29399):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_511731d00cf621d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29446)

  Получите элементы управления формой под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29446):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-169)

  Источник: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1687bde682a20db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29410)

  **Форма вызова [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29410):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb84e603a43c6775).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29460)

  Получить количество элементов управления формы под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29460):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-189)

  Источник: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28592d1167b2e5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29421)

  **Форма вызова [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29421):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_de9e437feb9669e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29432)

  **Форма вызова [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29432):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_748cf4e2c7674602).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36533)

  Сбросить эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36533):**

  ```lm2
  document\dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-281)

  Источник: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4caa5f9232517cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29332)

  **Форма вызова [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29332):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c246d2a418376b82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29343)

  **Форма вызова [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29343):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85ae3ed7f4bade9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29354)

  **Форма вызова [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29354):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdae01e628c791).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29365)

  **Форма вызова [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29365):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_149d134424d6c3e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29376)

  **Форма вызова [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29376):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9abb2c28aa279855).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36540)

  Отправьте эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36540):**

  ```lm2
  document\dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-259)

  Источник: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c78042ced323cd5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Input и button

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `button`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `form`, `type`, `default_value` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28850)

  **Форма вызова [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28850):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60208146b16e27cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28826)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28826):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-99)

  Источник: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4dae1c164648a04e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28838)

  **Форма вызова [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28838):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-243)

  Источник: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_539bd056c605830e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28861)

  **Форма вызова [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28861):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11e5d54dbb4f8cb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28812)

  **Форма вызова [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28812):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-229)

  Источник: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08c336c79b821f00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28872)

  **Форма вызова [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28872):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-226) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f20f751dc5fc6f32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28883)

  **Форма вызова [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28883):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4949959d8f9c6872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28778)

  **Форма вызова [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28778):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b16a01033af5df4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28766)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28766):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-113)

  Источник: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e5d19e4905587996).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28789)

  **Форма вызова [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28789):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5ea35bc137f167ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28895)

  **Форма вызова [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28895):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-236)

  Источник: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5459ca240bfbbb7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28800)

  **Форма вызова [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28800):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d57456a6152ba3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36552)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36552):**

  ```lm2
  document\dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-469)

  Источник: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55465c380e16d950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_blur](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)

- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36559)

  Нажмите на этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36559):**

  ```lm2
  document\dom\libdom\dom_html_input_element_click(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-529)

  Источник: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5814ba39534c6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_click](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)

- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36566)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36566):**

  ```lm2
  document\dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-489)

  Источник: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6786063f49a1ee52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_focus](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)

- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30612)

  **Форма вызова [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30612):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ca57ad5a28fb272).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_accept](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30623)

  **Форма вызова [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30623):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7153e33a136344b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_access_key](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30634)

  **Форма вызова [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30634):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_390a8211bc3367d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30645)

  **Форма вызова [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30645):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_18f02fae6dd59242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_alt](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30549)

  Получить проверенное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30549):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-166)

  Источник: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_382893322c54de57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)

- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30562)

  Получите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30562):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-239)

  Источник: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d67032cc2a46a01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_default_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)

- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30658)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30658):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-199)

  Источник: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fda0491e39f2897).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_default_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)

- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30575)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30575):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-110)

  Источник: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cd56a0038463e07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_disabled](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)

- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30600)

  **Форма вызова [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30600):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-444)

  Источник: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d3f24070fdf8bbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_form](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30524)

  **Форма вызова [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30524):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-430)

  Источник: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8b4940db58b1269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_max_length](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30669)

  **Форма вызова [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30669):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9c637c65ca4e62b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30588)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30588):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-138)

  Источник: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ede9d40d39a46322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_read_only](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)

- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30512)

  **Форма вызова [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30512):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-403)

  Источник: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebd2ef10d7ef2f3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_size](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30680)

  **Форма вызова [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30680):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6c7d45c526673c73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_src](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30535)

  **Форма вызова [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30535):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-416)

  Источник: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_722e2265af08847f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30691)

  **Форма вызова [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30691):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-399) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8455057e974dcab1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30702)

  **Форма вызова [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30702):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_401414b6842cf83e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30713)

  **Форма вызова [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30713):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ef69e3801d2bf568).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_get_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36573)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36573):**

  ```lm2
  document\dom\libdom\dom_html_input_element_select(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-509)

  Источник: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cdcd96195f1c242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_select](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)

- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30410)

  **Форма вызова [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30410):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_676c5496b7514b67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_accept](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30421)

  **Форма вызова [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30421):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d7faa55b8e6f22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_access_key](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30432)

  **Форма вызова [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30432):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_482d13d40748a60b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30443)

  **Форма вызова [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30443):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d966aa62c648f77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_alt](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30359)

  Установить проверенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30359):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-185)

  Источник: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2425e0d08692d18a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)

- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30372)

  Установите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30372):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-254)

  Источник: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2ec129e88aa6052e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_default_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)

- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30456)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30456):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-217)

  Источник: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f4bc41b617746d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_default_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)

- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30385)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30385):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-124)

  Источник: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_931ef66083aee89a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_disabled](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)

- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30725)

  **Форма вызова [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30725):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-437)

  Источник: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4758bbbf1a5d2fb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_max_length](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30467)

  **Форма вызова [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30467):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b902b24ebb479cfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30398)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30398):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-152)

  Источник: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33674863fbfd973e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_read_only](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)

- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30345)

  **Форма вызова [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30345):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-410)

  Источник: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d638dec61d6b0114).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_size](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30478)

  **Форма вызова [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30478):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b69e9358d3491e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_src](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30736)

  **Форма вызова [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30736):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-423)

  Источник: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_801c60260a23a4a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30489)

  **Форма вызова [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30489):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b16655879bbcc0ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30500)

  **Форма вызова [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30500):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3eeed90a8ad2a9a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_input_element_set_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

### Выбор из списка

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name`, `text` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `value`, `form`, `name`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32753)

  function

  **Форма вызова [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32753):**

  ```lm2
  document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-637)

  Источник: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0dbb77b8862760f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32738)

  Коллекция элементов OPTION этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32738):**

  ```lm2
  document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-483)

  Источник: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30e61df7138c4ddc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Форма вызова `dom_html_opt_group_element_get_form`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddccbd493f1616c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31980)

  Получите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31980):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-130)

  Источник: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6064da74e61ddc54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31993)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31993):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-281)

  Источник: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_953bb1c777e43382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32019)

  Публичные API

  **Форма вызова [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32019):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-95)

  Источник: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28613e4d7584f674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31966)

  Получите index этой опции в ее родительском элементе.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31966):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-255)

  Источник: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5a177184d7d8e78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32033)

  Получить свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32033):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-309)

  Источник: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f37746753c57f07e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32006)

  Получить выбранную недвижимость

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32006):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-345)

  Источник: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e42eb4232eee980).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32046)

  Получить текст, содержащийся в опции

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32046):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-241)

  Источник: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fc27b625ad228843).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32059)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32059):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-373)

  Источник: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebb5b5fc905c9d34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31899)

  Установите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31899):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-145)

  Источник: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df040ba60c044e13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31912)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31912):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-295)

  Источник: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd1ee1bc775e5e4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31939)

  Установите свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31939):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-327)

  Источник: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4eee432c9262df7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31925)

  Установить выбранное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31925):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-359)

  Источник: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19b85361600d53a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31952)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31952):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-402)

  Источник: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e97334399bfadd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32089)

  Получите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32089):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-97)

  Источник: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9cd26c0e24f905c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32119)

  Получить узел с определенным index

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32119):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-128)

  Источник: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc58562932d9a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32075)

  Получить узел в коллекции по имени

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32075):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-142)

  Источник: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_01728e8500111ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36583)

  Запросить ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36583):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-219)

  Источник: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d182eee94abb5bfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32103)

  Установите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32103):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-110)

  Источник: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f4baafd8a6c2be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36589)

  Выпустите ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36589):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-232)

  Источник: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c8e692e399103c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36783)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36783):**

  ```lm2
  document\dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-693)

  Источник: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ae2fef6cdc3bf79b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36790)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36790):**

  ```lm2
  document\dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-713)

  Источник: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bff1061d97c5f181).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32657)

  Отключен ли этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32657):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-497)

  Источник: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f6e2d958cf0e1ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32684)

  Получить форму, связанную с выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32684):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-465)

  Источник: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2700b8990220d450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32767)

  Получить количество опций в этом элементе выбора

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32767):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-423)

  Источник: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7dab384888552642).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32670)

  Может ли этот элемент быть выбран несколько раз

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32670):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-525)

  Источник: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40ba97213a57e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32698)

  Получить свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32698):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-553)

  Источник: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_dbd2c5732153f61c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32617)

  Получить порядковый index выбранного варианта

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32617):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-206)

  Источник: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2db8606d1ad09627).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32630)

  Получить свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32630):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-586)

  Источник: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2f7aac0e6793d12e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32643)

  Получить свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32643):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-614)

  Источник: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c3174129deb0c8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32711)

  Получить type управления выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32711):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-180)

  Источник: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4f5fb370fb547a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32724)

  Получить значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32724):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-303)

  Источник: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b009e187169dd64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32515)

  **Форма вызова [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32515):**

  ```lm2
  document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-650)

  Источник: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1c90ccabe7672af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32563)

  Установить отключенный статус этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32563):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-511)

  Источник: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_313f2d68462bba87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32781)

  Установите количество опций в этом элементе выбора

  **Результат:** DOM_NOT_SUPPORTED_ERR.

  todo: как быть с установкой длины object дочерних опций?

  **Форма вызова [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32781):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-449)

  Источник: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9459654aa2d4df38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32576)

  Установите, может ли этот элемент быть выбран несколько раз.

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32576):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-539)

  Источник: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aca48347373e92de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32590)

  Установите свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32590):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-569)

  Источник: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_013cd27fd0d87091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32523)

  Установить порядковый index выбранной опции

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32523):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-264)

  Источник: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_687b7f7b915f167a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32536)

  Установите свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32536):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-600)

  Источник: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d4d14ddae1d214d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32549)

  Установите свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32549):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-628)

  Источник: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50893561f482bab5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32603)

  Установите значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32603):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-363)

  Источник: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63bb3f731f5c16d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Многострочный текст

| Аргументы | Назначение и использование |
| --- | --- |
| `text_area`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `default_value`, `form`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36627)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36627):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-470)

  Источник: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5834803e39f58b3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36634)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36634):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-490)

  Источник: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_58fa931c5f79750b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34208)

  **Форма вызова [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34208):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a4c98494b4f54d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34135)

  **Форма вызова [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34135):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-417)

  Источник: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5b12ee2bdf69728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34221)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34221):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-171)

  Источник: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e6ccc14cba74d18b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34171)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34171):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-115)

  Источник: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_849548b24122d699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34196)

  **Форма вызова [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34196):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-445)

  Источник: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e0f4f75a52870ea2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34232)

  **Форма вызова [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34232):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2aadcf3288c98bc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34184)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34184):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-143)

  Источник: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1dffd820ec8353b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34146)

  **Форма вызова [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34146):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-431)

  Источник: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f87ca8e1ec325103).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34157)

  **Форма вызова [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34157):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-403)

  Источник: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a15595e2059bbaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34243)

  **Форма вызова [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34243):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-391)

  Источник: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff68915e4fa87800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34256)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34256):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-221)

  Источник: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08a066ac532aea5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36641)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36641):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-510)

  Источник: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1ba941f6b32a98c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34086)

  **Форма вызова [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34086):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3ced66a9ef5ea515).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34268)

  **Форма вызова [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34268):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-424)

  Источник: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2671760ae9a61793).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34099)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34099):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-199)

  Источник: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebf24f00a2147ff0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34061)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34061):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-129)

  Источник: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db061440ab21df20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34110)

  **Форма вызова [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34110):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5fd45fda6412908).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34074)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34074):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-157)

  Источник: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9063d959d5bb97d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34279)

  **Форма вызова [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34279):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-438)

  Источник: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49fdcdefee9fc2d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34290)

  **Форма вызова [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34290):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-410)

  Источник: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b867f43a4314063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34123)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34123):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-254)

  Источник: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1193afdccb8e0d41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Метки, группы и вспомогательные свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `form` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `html_for`, `col` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35098)

  **Форма вызова [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35098):**

  ```lm2
  document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-323)

  Источник: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e4bf9ae39c65aa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29202)

  **Форма вызова [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29202):**

  ```lm2
  document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-160)

  Источник: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_758854657d378332).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29252)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29252):**

  ```lm2
  document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=ru#line-155)

  Источник: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2be6f0c4f588a55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30774)

  Получить элемент формы, содержащий этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30774):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-195)

  Источник: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47daf23bcb4b4c70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30823)

  **Форма вызова [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30823):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8be4cbea49bd8977).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30811)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30811):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-152)

  Источник: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b42e50bc2d8e7d76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30834)

  **Форма вызова [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30834):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_21dc87df11428144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30786)

  **Форма вызова [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30786):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_726bcc992c9cba30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30797)

  **Форма вызова [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30797):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9665f8ece46a1e88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30871)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30871):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-96)

  Источник: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c64015770f9fc4ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31579)

  **Форма вызова [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31579):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-260)

  Источник: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63617727dbe9cafd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_form](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
