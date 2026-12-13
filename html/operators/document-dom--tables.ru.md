# Таблицы

Таблицы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L27070) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-tables"></a>
## Таблицы

Таблица DOM содержит секции, строки и ячейки. Операции вставки меняют состав, а свойства ячеек и столбцов задают объединение, выравнивание и оформление.

### Таблица и секции

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `table`, `table_section` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33628)

  **Форма вызова [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33628):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-150)

  Источник: [html_tablecaption_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:33621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33621)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92c26a22fb15da4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33616)

  **Форма вызова [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33616):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-167)

  Источник: [html_tablecaption_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:33609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33609)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_37ceaa49e088f954).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L34315)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L34315):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-452)

  Источник: [html_table_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-445) · [html_table_element.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:34306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_187f090cba1fc744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34328)

  Получите или создайте ножку стола

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34328):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-525)

  Источник: [html_table_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-518) · [html_table_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:34319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34319)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb193551fd4a003f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L34341)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L34341):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-601)

  Источник: [html_table_element.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-594) · [html_table_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f8b6e8b5e9792ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L37402)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L37402):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  **Реализация C:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-497)

  Источник: [html_table_element.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-491) · [html_table_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:37395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37395)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc91010144783839).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34120)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34120):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-909)

  Источник: [html_table_element.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-903) · [html_table_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:34111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_087ff465031dc21e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L37409)

  Удалить таблицу Foot, если она существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L37409):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  **Реализация C:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-573)

  Источник: [html_table_element.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-567) · [html_table_element.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:37395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37395)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_980c7403605c795e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L37416)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L37416):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  **Реализация C:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-650)

  Источник: [html_table_element.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-644) · [html_table_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:37395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-37395)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e0dc51d82d56e0c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34391)

  **Форма вызова [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34391):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:34384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34384)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b473a89a2c0656dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34402)

  **Форма вызова [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34402):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:34395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34395)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa1a17cafd19030d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L34413)

  **Форма вызова [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L34413):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:34406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34406)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_90388615679fec09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L34354)

  Получить заголовок Атрибут

  **Форма вызова [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L34354):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-205)

  Источник: [html_table_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-200) · [html_table_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:34346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34346)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d1da6617797d345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L34424)

  **Форма вызова [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L34424):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:34417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34417)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9fd8d3487d0075ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L34435)

  **Форма вызова [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L34435):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:34428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34428)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e271bbf4f3079bac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L34446)

  **Форма вызова [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L34446):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:34439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34439)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bd4003bc448b5b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34288)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34288):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  <a id="worked-capi_35a323ac58e0482d"></a>
  **Пример на LMX · `dom_html_table_element_get_rows`**

  Вызовем `dom_html_table_element_get_rows` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_element_get_rows(element rows)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-401)

  Источник: [html_table_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-394) · [html_table_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:34279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35a323ac58e0482d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L34457)

  **Форма вызова [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L34457):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:34450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34450)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db010afe0722d046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L34468)

  **Форма вызова [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L34468):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:34461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34461)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a2c8a5712c40c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L34301)

  Получите коллекцию tBodies.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L34301):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  **Реализация C:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-436)

  Источник: [html_table_element.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-428) · [html_table_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:34292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34292)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a372078298c5183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34367)

  Получите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34367):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-322)

  Источник: [html_table_element.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-317) · [html_table_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:34359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34359)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c9bc747b814e911).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L34379)

  Получите атрибут t_head.

  **Форма вызова [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L34379):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-264)

  Источник: [html_table_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-259) · [html_table_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:34371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34371)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ffcb674566d17226).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L34479)

  **Форма вызова [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L34479):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:34472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34472)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1f627f46348f578d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34136)

  Вставьте новую строку в таблицу

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34136):**

  ```lm2
  document\dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  **Реализация C:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-737)

  Источник: [html_table_element.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-730) · [html_table_element.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:34125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34125)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff26a79e893e6a8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34186)

  **Форма вызова [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34186):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:34179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34179)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a401d3645173c02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34197)

  **Форма вызова [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34197):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:34190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34190)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f174fe0a00aa70e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L34208)

  **Форма вызова [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L34208):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:34201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34201)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa170241b3748787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L34149)

  Установите атрибут заголовка

  **Форма вызова [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L34149):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-233)

  Источник: [html_table_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-227) · [html_table_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:34141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e7f265a2a9f1dc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L34219)

  **Форма вызова [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L34219):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:34212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34212)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e081becaa0e2ce3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L34230)

  **Форма вызова [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L34230):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:34223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34223)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7c9642e4723831b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L34241)

  **Форма вызова [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L34241):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:34234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34592fcfe5e17ddf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L34252)

  **Форма вызова [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L34252):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:34245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34245)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb8e3b130c8d8b36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L34263)

  **Форма вызова [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L34263):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:34256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34256)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8eda634145b9bc91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34162)

  Установите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L34162):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-349)

  Источник: [html_table_element.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-344) · [html_table_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34154)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d850e5c0c7eb62e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L34174)

  Установите атрибут t_head.

  **Форма вызова [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L34174):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-291)

  Источник: [html_table_element.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-285) · [html_table_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:34166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34166)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0e37df86724cf993).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L34274)

  **Форма вызова [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L34274):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:34267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34267)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b730a65f92bf55cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34676)

  Удалить строку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34676):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-297)

  Источник: [html_tablesection_element.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-290) · [html_tablesection_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:34667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e3d4fee4b93ab51).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34763)

  **Форма вызова [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34763):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34756)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_20d7c17124f43f22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34785)

  **Форма вызова [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34785):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:34778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34778)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_986b151785d76786).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34774)

  **Форма вызова [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34774):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:34767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34767)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43d5d72ddba8fd81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34751)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34751):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  **Реализация C:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-214)

  Источник: [html_tablesection_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-207) · [html_tablesection_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:34742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34742)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93dd0a21d9ba0bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34796)

  **Форма вызова [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34796):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:34789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34789)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8062387995cf464d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34692)

  Вставить строку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34692):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  **Реализация C:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-230)

  Источник: [html_tablesection_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-223) · [html_tablesection_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:34681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34681)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e43615b82e8308ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34704)

  **Форма вызова [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34704):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:34697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34697)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfed6a2cdfc1bd76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34726)

  **Форма вызова [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34726):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:34719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34719)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73da1feecc841468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34715)

  **Форма вызова [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34715):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:34708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34708)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97d0256dbb2d8e24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34737)

  **Форма вызова [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34737):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:34730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34730)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8f6ec26b6fe286b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Строки

| Аргументы | Назначение и использование |
| --- | --- |
| `table`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `cells`, `cell` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L34493)

  Удалить ячейку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L34493):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-433)

  Источник: [html_tablerow_element.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-426) · [html_tablerow_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34484)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efa90f303973d442).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34618)

  **Форма вызова [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34618):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:34611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34611)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2703fab552c3eea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34629)

  **Форма вызова [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34629):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34622)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c424fe25c67c51b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L34606)

  Получить коллекцию Cells

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L34606):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  <a id="worked-capi_163e0611e5cfed46"></a>
  **Пример на LMX · `dom_html_table_row_element_get_cells`**

  Вызовем `dom_html_table_row_element_get_cells` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_row_element_get_cells(element cells)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-350)

  Источник: [html_tablerow_element.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-343) · [html_tablerow_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:34597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34597)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_163e0611e5cfed46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34651)

  **Форма вызова [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34651):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34644)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_973a6ba63d42786e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34640)

  **Форма вызова [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34640):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:34633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34633)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d69ec8086a80cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L34579)

  Получить index строки в логическом порядке

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L34579):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-203)

  Источник: [html_tablerow_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-196) · [html_tablerow_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:34570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34570)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50a83641e22ef8f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L34592)

  Получить index строки в ее разделе

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L34592):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  **Реализация C:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-300)

  Источник: [html_tablerow_element.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-293) · [html_tablerow_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:34583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34583)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30c67cd5cb2e7ed8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34662)

  **Форма вызова [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34662):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:34655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34655)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c15b3d51787e78c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L34509)

  Вставить ячейку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L34509):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  **Реализация C:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-366)

  Источник: [html_tablerow_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-359) · [html_tablerow_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:34498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34498)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cddb5d3527342110).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34521)

  **Форма вызова [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34521):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:34514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34514)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_39e3b69f1ab564c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34532)

  **Форма вызова [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34532):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:34525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34525)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a87d7bcefc3f20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34554)

  **Форма вызова [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34554):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:34547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34547)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6089a2411282165e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34543)

  **Форма вызова [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34543):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:34536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34536)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde6fcf4f5237469).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34565)

  **Форма вызова [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34565):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:34558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34558)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3a978eaa11178fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Ячейки

| Аргументы | Назначение и использование |
| --- | --- |
| `table_cell`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33858)

  **Форма вызова [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33858):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:33851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33851)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7d350bfe7d4102a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33869)

  **Форма вызова [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33869):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:33862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33862)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4cdfb9873347d45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33880)

  **Форма вызова [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33880):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:33873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33873)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfe2b16d7c54f89e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33891)

  **Форма вызова [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33891):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:33884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33884)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17590f593e60a8ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L33683)

  Получите свойство cell_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L33683):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  **Реализация C:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-207)

  Источник: [html_tablecell_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-200) · [html_tablecell_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:33674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33674)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36bb363bc8925b74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33913)

  **Форма вызова [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33913):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:33906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33906)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7f868f00aa2d40fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33902)

  **Форма вызова [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33902):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:33895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33895)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfce7067d6a52461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33819)

  Получите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33819):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-266)

  Источник: [html_tablecell_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-259) · [html_tablecell_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:33810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33810)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_123dd34c02f75b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33924)

  **Форма вызова [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33924):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:33917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33917)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde79d56d0761f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33935)

  **Форма вызова [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33935):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:33928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33928)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_54a6e7774694bb5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33846)

  Получите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33846):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-322)

  Источник: [html_tablecell_element.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-315) · [html_tablecell_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:33837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33837)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f0d2eda9a8362ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33832)

  Получите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33832):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-294)

  Источник: [html_tablecell_element.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-287) · [html_tablecell_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:33823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33823)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b2ddcda1f3bd3ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33946)

  **Форма вызова [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33946):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:33939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33939)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_81c0fa5bb5b7616e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33957)

  **Форма вызова [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33957):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:33950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_951da6b1e9efd2ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33968)

  **Форма вызова [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33968):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  <a id="worked-capi_86a09224c66186af"></a>
  **Пример на LMX · `dom_html_table_cell_element_get_width`**

  Вызовем `dom_html_table_cell_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_cell_element_get_width(table_cell width)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:33961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33961)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_86a09224c66186af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L33695)

  **Форма вызова [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L33695):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:33688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33688)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16251a62351470e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33706)

  **Форма вызова [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33706):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33699)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_761932a50f00ae73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L33717)

  **Форма вызова [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L33717):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:33710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33710)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b363352cd55f243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33728)

  **Форма вызова [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33728):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:33721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33721)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd55cbd896cf7ec8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33750)

  **Форма вызова [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33750):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:33743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33743)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c10295c2f1675b29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33739)

  **Форма вызова [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33739):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:33732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13906546941367b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L33642)

  Установите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L33642):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-280)

  Источник: [html_tablecell_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-273) · [html_tablecell_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:33633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33633)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_159b4f81ac0ba10a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33761)

  **Форма вызова [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33761):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:33754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33754)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_370080f7cec285e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33772)

  **Форма вызова [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33772):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:33765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33765)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e85be3f2f20ce6e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33669)

  Установите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33669):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-336)

  Источник: [html_tablecell_element.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-329) · [html_tablecell_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:33660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33660)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf6e827514eb137c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L33655)

  Установите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L33655):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-308)

  Источник: [html_tablecell_element.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-301) · [html_tablecell_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:33646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33646)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be8b498e7419e589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33783)

  **Форма вызова [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33783):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:33776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33776)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df498e9ac430510c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33794)

  **Форма вызова [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33794):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:33787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33787)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8297dd3719a733f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33805)

  **Форма вызова [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33805):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:33798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33798)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c29e0f4cf591fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Столбцы и группы столбцов

| Аргументы | Назначение и использование |
| --- | --- |
| `table_col` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34049)

  **Форма вызова [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34049):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34042)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf086ae0d6395a37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34071)

  **Форма вызова [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34071):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:34064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c188e2f953473ffa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34060)

  **Форма вызова [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34060):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34053)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1a97c9144dca986).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L34037)

  Получить свойство ширины

  **Форма вызова [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L34037):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-92)

  Источник: [html_tablecol_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-87) · [html_tablecol_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:34029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34029)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4be38122f1e9ea17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34082)

  **Форма вызова [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34082):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:34075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34075)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34a9e439966816da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L34093)

  **Форма вызова [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L34093):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  <a id="worked-capi_08845ddee151fd97"></a>
  **Пример на LMX · `dom_html_table_col_element_get_width`**

  Вызовем `dom_html_table_col_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_col_element_get_width(table_col width)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34086)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08845ddee151fd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33980)

  **Форма вызова [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33980):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:33973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33973)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24f7aa8afa3d9984).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34002)

  **Форма вызова [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34002):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:33995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33995)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7138dffad50a6383).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33991)

  **Форма вызова [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33991):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33984)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b1e2d6f4ee2d606).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L34106)

  Установите свойство ширины

  **Форма вызова [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L34106):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-104)

  Источник: [html_tablecol_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-99) · [html_tablecol_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34098)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35be6466d55cf723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34013)

  **Форма вызова [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34013):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:34006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34006)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ae555027d82ab74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L34024)

  **Форма вызова [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L34024):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:34017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34017)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee5c98835baa2ed1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
