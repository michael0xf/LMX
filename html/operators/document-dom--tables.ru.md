# Таблицы

Таблицы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26492) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-tables"></a>
## Таблицы

Таблица DOM содержит секции, строки и ячейки. Операции вставки меняют состав, а свойства ячеек и столбцов задают объединение, выравнивание и оформление.

### Таблица и секции

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `table`, `table_section` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32019)

  **Форма вызова [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32019):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-150)

  Источник: [html_tablecaption_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:32012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32012)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92c26a22fb15da4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32007)

  **Форма вызова [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32007):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-167)

  Источник: [html_tablecaption_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32000)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_37ceaa49e088f954).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32706)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32706):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-452)

  Источник: [html_table_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-445) · [html_table_element.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:32697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32697)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_187f090cba1fc744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32719)

  Получите или создайте ножку стола

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32719):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-525)

  Источник: [html_table_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-518) · [html_table_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:32710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32710)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb193551fd4a003f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32732)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32732):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-601)

  Источник: [html_table_element.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-594) · [html_table_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:32723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32723)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f8b6e8b5e9792ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35793)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35793):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  **Реализация C:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-497)

  Источник: [html_table_element.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-491) · [html_table_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:35786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35786)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc91010144783839).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32511)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32511):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-909)

  Источник: [html_table_element.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-903) · [html_table_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:32502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32502)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_087ff465031dc21e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35800)

  Удалить таблицу Foot, если она существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35800):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  **Реализация C:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-573)

  Источник: [html_table_element.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-567) · [html_table_element.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:35786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35786)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_980c7403605c795e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35807)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35807):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  **Реализация C:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-650)

  Источник: [html_table_element.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-644) · [html_table_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:35786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35786)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e0dc51d82d56e0c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32782)

  **Форма вызова [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32782):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:32775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32775)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b473a89a2c0656dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32793)

  **Форма вызова [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32793):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:32786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32786)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa1a17cafd19030d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32804)

  **Форма вызова [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32804):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:32797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32797)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_90388615679fec09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32745)

  Получить заголовок Атрибут

  **Форма вызова [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32745):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-205)

  Источник: [html_table_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-200) · [html_table_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:32737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32737)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d1da6617797d345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32815)

  **Форма вызова [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32815):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:32808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32808)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9fd8d3487d0075ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32826)

  **Форма вызова [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32826):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:32819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32819)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e271bbf4f3079bac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32837)

  **Форма вызова [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32837):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:32830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32830)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bd4003bc448b5b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32679)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32679):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  <a id="worked-capi_35a323ac58e0482d"></a>
  **Пример на LMX · `dom_html_table_element_get_rows`**

  Вызовем `dom_html_table_element_get_rows` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document\dom\libdom\dom_exception document\dom\libdom\dom_html_table_element_get_rows(element rows)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-401)

  Источник: [html_table_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-394) · [html_table_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:32670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32670)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35a323ac58e0482d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32848)

  **Форма вызова [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32848):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:32841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32841)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db010afe0722d046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32859)

  **Форма вызова [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32859):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:32852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32852)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a2c8a5712c40c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32692)

  Получите коллекцию tBodies.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32692):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  **Реализация C:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-436)

  Источник: [html_table_element.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-428) · [html_table_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:32683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32683)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a372078298c5183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32758)

  Получите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32758):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-322)

  Источник: [html_table_element.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-317) · [html_table_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:32750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32750)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c9bc747b814e911).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32770)

  Получите атрибут t_head.

  **Форма вызова [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32770):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-264)

  Источник: [html_table_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-259) · [html_table_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:32762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32762)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ffcb674566d17226).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32870)

  **Форма вызова [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32870):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:32863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32863)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1f627f46348f578d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32527)

  Вставьте новую строку в таблицу

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32527):**

  ```lm2
  document\dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  **Реализация C:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-737)

  Источник: [html_table_element.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-730) · [html_table_element.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:32516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32516)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff26a79e893e6a8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32577)

  **Форма вызова [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32577):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:32570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32570)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a401d3645173c02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32588)

  **Форма вызова [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32588):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:32581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32581)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f174fe0a00aa70e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32599)

  **Форма вызова [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32599):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:32592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32592)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa170241b3748787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32540)

  Установите атрибут заголовка

  **Форма вызова [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32540):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-233)

  Источник: [html_table_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-227) · [html_table_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:32532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32532)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e7f265a2a9f1dc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32610)

  **Форма вызова [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32610):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:32603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32603)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e081becaa0e2ce3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32621)

  **Форма вызова [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32621):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:32614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32614)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7c9642e4723831b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32632)

  **Форма вызова [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32632):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:32625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32625)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34592fcfe5e17ddf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32643)

  **Форма вызова [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32643):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:32636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32636)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb8e3b130c8d8b36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32654)

  **Форма вызова [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32654):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:32647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8eda634145b9bc91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32553)

  Установите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32553):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-349)

  Источник: [html_table_element.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-344) · [html_table_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:32545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32545)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d850e5c0c7eb62e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32565)

  Установите атрибут t_head.

  **Форма вызова [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32565):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-291)

  Источник: [html_table_element.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-285) · [html_table_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:32557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32557)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0e37df86724cf993).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32665)

  **Форма вызова [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32665):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32658)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b730a65f92bf55cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33067)

  Удалить строку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33067):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-297)

  Источник: [html_tablesection_element.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-290) · [html_tablesection_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33058)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e3d4fee4b93ab51).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33154)

  **Форма вызова [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33154):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:33147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_20d7c17124f43f22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33176)

  **Форма вызова [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33176):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:33169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33169)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_986b151785d76786).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33165)

  **Форма вызова [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33165):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:33158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33158)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43d5d72ddba8fd81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33142)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33142):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  **Реализация C:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-214)

  Источник: [html_tablesection_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-207) · [html_tablesection_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:33133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33133)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93dd0a21d9ba0bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33187)

  **Форма вызова [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33187):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:33180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8062387995cf464d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33083)

  Вставить строку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33083):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  **Реализация C:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-230)

  Источник: [html_tablesection_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-223) · [html_tablesection_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:33072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33072)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e43615b82e8308ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33095)

  **Форма вызова [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33095):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:33088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33088)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfed6a2cdfc1bd76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33117)

  **Форма вызова [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33117):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:33110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73da1feecc841468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33106)

  **Форма вызова [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33106):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:33099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33099)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97d0256dbb2d8e24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33128)

  **Форма вызова [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33128):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:33121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33121)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8f6ec26b6fe286b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Строки

| Аргументы | Назначение и использование |
| --- | --- |
| `table`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `cells`, `cell` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32884)

  Удалить ячейку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32884):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-433)

  Источник: [html_tablerow_element.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-426) · [html_tablerow_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:32875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32875)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efa90f303973d442).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33009)

  **Форма вызова [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33009):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:33002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33002)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2703fab552c3eea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33020)

  **Форма вызова [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33020):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33013)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c424fe25c67c51b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32997)

  Получить коллекцию Cells

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32997):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  <a id="worked-capi_163e0611e5cfed46"></a>
  **Пример на LMX · `dom_html_table_row_element_get_cells`**

  Вызовем `dom_html_table_row_element_get_cells` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document\dom\libdom\dom_exception document\dom\libdom\dom_html_table_row_element_get_cells(element cells)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-350)

  Источник: [html_tablerow_element.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-343) · [html_tablerow_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:32988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32988)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_163e0611e5cfed46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33042)

  **Форма вызова [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33042):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:33035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33035)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_973a6ba63d42786e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33031)

  **Форма вызова [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33031):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:33024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33024)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d69ec8086a80cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32970)

  Получить index строки в логическом порядке

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32970):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-203)

  Источник: [html_tablerow_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-196) · [html_tablerow_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:32961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32961)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50a83641e22ef8f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32983)

  Получить index строки в ее разделе

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32983):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  **Реализация C:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-300)

  Источник: [html_tablerow_element.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-293) · [html_tablerow_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:32974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32974)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30c67cd5cb2e7ed8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33053)

  **Форма вызова [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33053):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:33046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33046)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c15b3d51787e78c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32900)

  Вставить ячейку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32900):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  **Реализация C:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-366)

  Источник: [html_tablerow_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-359) · [html_tablerow_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:32889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32889)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cddb5d3527342110).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32912)

  **Форма вызова [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32912):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:32905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32905)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_39e3b69f1ab564c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32923)

  **Форма вызова [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32923):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:32916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32916)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a87d7bcefc3f20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32945)

  **Форма вызова [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32945):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:32938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32938)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6089a2411282165e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32934)

  **Форма вызова [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32934):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:32927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde6fcf4f5237469).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32956)

  **Форма вызова [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32956):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:32949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32949)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3a978eaa11178fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Ячейки

| Аргументы | Назначение и использование |
| --- | --- |
| `table_cell`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32249)

  **Форма вызова [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32249):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:32242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32242)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7d350bfe7d4102a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32260)

  **Форма вызова [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32260):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:32253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32253)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4cdfb9873347d45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32271)

  **Форма вызова [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32271):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:32264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32264)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfe2b16d7c54f89e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32282)

  **Форма вызова [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32282):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:32275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32275)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17590f593e60a8ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32074)

  Получите свойство cell_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32074):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  **Реализация C:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-207)

  Источник: [html_tablecell_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-200) · [html_tablecell_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32065)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36bb363bc8925b74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32304)

  **Форма вызова [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32304):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:32297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32297)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7f868f00aa2d40fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32293)

  **Форма вызова [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32293):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:32286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32286)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfce7067d6a52461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32210)

  Получите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32210):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-266)

  Источник: [html_tablecell_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-259) · [html_tablecell_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:32201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32201)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_123dd34c02f75b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32315)

  **Форма вызова [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32315):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:32308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32308)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde79d56d0761f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32326)

  **Форма вызова [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32326):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:32319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32319)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_54a6e7774694bb5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32237)

  Получите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32237):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-322)

  Источник: [html_tablecell_element.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-315) · [html_tablecell_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:32228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32228)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f0d2eda9a8362ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32223)

  Получите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32223):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-294)

  Источник: [html_tablecell_element.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-287) · [html_tablecell_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:32214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32214)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b2ddcda1f3bd3ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32337)

  **Форма вызова [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32337):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:32330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32330)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_81c0fa5bb5b7616e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32348)

  **Форма вызова [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32348):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:32341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_951da6b1e9efd2ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32359)

  **Форма вызова [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32359):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  <a id="worked-capi_86a09224c66186af"></a>
  **Пример на LMX · `dom_html_table_cell_element_get_width`**

  Вызовем `dom_html_table_cell_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document\dom\libdom\dom_exception document\dom\libdom\dom_html_table_cell_element_get_width(table_cell width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:32352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32352)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_86a09224c66186af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32086)

  **Форма вызова [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32086):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32079)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16251a62351470e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32097)

  **Форма вызова [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32097):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:32090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32090)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_761932a50f00ae73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32108)

  **Форма вызова [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32108):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:32101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32101)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b363352cd55f243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32119)

  **Форма вызова [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32119):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:32112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32112)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd55cbd896cf7ec8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32141)

  **Форма вызова [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32141):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:32134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32134)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c10295c2f1675b29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32130)

  **Форма вызова [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32130):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:32123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32123)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13906546941367b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32033)

  Установите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32033):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-280)

  Источник: [html_tablecell_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-273) · [html_tablecell_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:32024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32024)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_159b4f81ac0ba10a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32152)

  **Форма вызова [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32152):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:32145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32145)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_370080f7cec285e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32163)

  **Форма вызова [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32163):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:32156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32156)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e85be3f2f20ce6e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32060)

  Установите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32060):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-336)

  Источник: [html_tablecell_element.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-329) · [html_tablecell_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:32051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32051)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf6e827514eb137c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32046)

  Установите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32046):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-308)

  Источник: [html_tablecell_element.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-301) · [html_tablecell_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:32037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32037)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be8b498e7419e589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32174)

  **Форма вызова [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32174):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:32167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32167)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df498e9ac430510c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32185)

  **Форма вызова [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32185):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:32178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32178)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8297dd3719a733f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32196)

  **Форма вызова [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32196):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:32189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32189)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c29e0f4cf591fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Столбцы и группы столбцов

| Аргументы | Назначение и использование |
| --- | --- |
| `table_col` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32440)

  **Форма вызова [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32440):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:32433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf086ae0d6395a37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32462)

  **Форма вызова [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32462):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:32455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32455)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c188e2f953473ffa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32451)

  **Форма вызова [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32451):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:32444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32444)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1a97c9144dca986).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32428)

  Получить свойство ширины

  **Форма вызова [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32428):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-92)

  Источник: [html_tablecol_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-87) · [html_tablecol_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:32420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32420)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4be38122f1e9ea17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32473)

  **Форма вызова [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32473):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:32466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32466)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34a9e439966816da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32484)

  **Форма вызова [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32484):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  <a id="worked-capi_08845ddee151fd97"></a>
  **Пример на LMX · `dom_html_table_col_element_get_width`**

  Вызовем `dom_html_table_col_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document\dom\libdom\dom_exception document\dom\libdom\dom_html_table_col_element_get_width(table_col width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:32477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32477)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08845ddee151fd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32371)

  **Форма вызова [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32371):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:32364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32364)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24f7aa8afa3d9984).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32393)

  **Форма вызова [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32393):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:32386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32386)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7138dffad50a6383).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32382)

  **Форма вызова [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32382):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:32375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32375)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b1e2d6f4ee2d606).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32497)

  Установите свойство ширины

  **Форма вызова [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32497):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-104)

  Источник: [html_tablecol_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-99) · [html_tablecol_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:32489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32489)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35be6466d55cf723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32404)

  **Форма вызова [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32404):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32397)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ae555027d82ab74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32415)

  **Форма вызова [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32415):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:32408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32408)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee5c98835baa2ed1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
