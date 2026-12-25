# Таблицы

Таблицы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.dom`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-tables"></a>
## Таблицы

Таблица DOM содержит секции, строки и ячейки. Операции вставки меняют состав, а свойства ячеек и столбцов задают объединение, выравнивание и оформление.

### Таблица и секции

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `table`, `table_section` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document.dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32018)

  **Форма вызова [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32018):**

  ```lm2
  document.dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-150)

  Источник: [html_tablecaption_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:32011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92c26a22fb15da4d).

  <a id="reading-method-capi_92c26a22fb15da4d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32006)

  **Форма вызова [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32006):**

  ```lm2
  document.dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-186) · [тело макроса: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=ru#line-167)

  Источник: [html_tablecaption_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:31999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31999)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_37ceaa49e088f954).

  <a id="reading-method-capi_37ceaa49e088f954"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32705)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32705):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-452)

  Источник: [html_table_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-445) · [html_table_element.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-100) · [LMX adapter: document.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32696)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_187f090cba1fc744).

  <a id="reading-method-capi_187f090cba1fc744"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32718)

  Получите или создайте ножку стола

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32718):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-525)

  Источник: [html_table_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-518) · [html_table_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-114) · [LMX adapter: document.lm2:32709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32709)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb193551fd4a003f).

  <a id="reading-method-capi_cb193551fd4a003f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32731)

  Получить или создать заголовок таблицы

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32731):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-601)

  Источник: [html_table_element.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-594) · [html_table_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-107) · [LMX adapter: document.lm2:32722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32722)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f8b6e8b5e9792ac).

  <a id="reading-method-capi_0f8b6e8b5e9792ac"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35792)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35792):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  **Реализация C:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-497)

  Источник: [html_table_element.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-491) · [html_table_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-104) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35785)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc91010144783839).

  <a id="reading-method-capi_bc91010144783839"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32510)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32510):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-909)

  Источник: [html_table_element.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-903) · [html_table_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-125) · [LMX adapter: document.lm2:32501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32501)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_087ff465031dc21e).

  <a id="reading-method-capi_087ff465031dc21e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35799)

  Удалить таблицу Foot, если она существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35799):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  **Реализация C:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-573)

  Источник: [html_table_element.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-567) · [html_table_element.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-118) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35785)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_980c7403605c795e).

  <a id="reading-method-capi_980c7403605c795e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35806)

  Удалить заголовок таблицы, если он существует.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35806):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  **Реализация C:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-650)

  Источник: [html_table_element.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-644) · [html_table_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-111) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35785)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e0dc51d82d56e0c).

  <a id="reading-method-capi_4e0dc51d82d56e0c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32781)

  **Форма вызова [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32781):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-46) · [LMX adapter: document.lm2:32774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32774)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b473a89a2c0656dc).

  <a id="reading-method-capi_b473a89a2c0656dc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32792)

  **Форма вызова [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32792):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-52) · [LMX adapter: document.lm2:32785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32785)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa1a17cafd19030d).

  <a id="reading-method-capi_fa1a17cafd19030d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32803)

  **Форма вызова [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32803):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-58) · [LMX adapter: document.lm2:32796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32796)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_90388615679fec09).

  <a id="reading-method-capi_90388615679fec09"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32744)

  Получить заголовок Атрибут

  **Форма вызова [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32744):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-205)

  Источник: [html_table_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-200) · [html_table_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:32736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32736)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d1da6617797d345).

  <a id="reading-method-capi_8d1da6617797d345"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32814)

  **Форма вызова [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32814):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-64) · [LMX adapter: document.lm2:32807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32807)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9fd8d3487d0075ad).

  <a id="reading-method-capi_9fd8d3487d0075ad"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32825)

  **Форма вызова [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32825):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-70) · [LMX adapter: document.lm2:32818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32818)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e271bbf4f3079bac).

  <a id="reading-method-capi_e271bbf4f3079bac"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32836)

  **Форма вызова [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32836):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-76) · [LMX adapter: document.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32829)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0bd4003bc448b5b9).

  <a id="reading-method-capi_0bd4003bc448b5b9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32678)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32678):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  <a id="worked-capi_35a323ac58e0482d"></a>
  **Пример на LMX · `dom_html_table_element_get_rows`**

  Вызовем `dom_html_table_element_get_rows` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_element_get_rows(element rows)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-401)

  Источник: [html_table_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-394) · [html_table_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-40) · [LMX adapter: document.lm2:32669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32669)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35a323ac58e0482d).

  <a id="reading-method-capi_35a323ac58e0482d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32847)

  **Форма вызова [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32847):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-82) · [LMX adapter: document.lm2:32840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32840)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db010afe0722d046).

  <a id="reading-method-capi_db010afe0722d046"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32858)

  **Форма вызова [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32858):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-88) · [LMX adapter: document.lm2:32851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32851)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a2c8a5712c40c54).

  <a id="reading-method-capi_8a2c8a5712c40c54"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32691)

  Получите коллекцию tBodies.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32691):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  **Реализация C:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-436)

  Источник: [html_table_element.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-428) · [html_table_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-43) · [LMX adapter: document.lm2:32682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32682)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a372078298c5183).

  <a id="reading-method-capi_7a372078298c5183"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32757)

  Получите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32757):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-322)

  Источник: [html_table_element.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-317) · [html_table_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-34) · [LMX adapter: document.lm2:32749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32749)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3c9bc747b814e911).

  <a id="reading-method-capi_3c9bc747b814e911"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32769)

  Получите атрибут t_head.

  **Форма вызова [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32769):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-264)

  Источник: [html_table_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-259) · [html_table_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-28) · [LMX adapter: document.lm2:32761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32761)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ffcb674566d17226).

  <a id="reading-method-capi_ffcb674566d17226"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32869)

  **Форма вызова [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32869):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-154)

  Источник: [html_table_element.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-94) · [LMX adapter: document.lm2:32862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32862)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1f627f46348f578d).

  <a id="reading-method-capi_1f627f46348f578d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32526)

  Вставьте новую строку в таблицу

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32526):**

  ```lm2
  document.dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  **Реализация C:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-737)

  Источник: [html_table_element.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-730) · [html_table_element.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-121) · [LMX adapter: document.lm2:32515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32515)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff26a79e893e6a8b).

  <a id="reading-method-capi_ff26a79e893e6a8b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32576)

  **Форма вызова [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32576):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-190) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-49) · [LMX adapter: document.lm2:32569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32569)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a401d3645173c02).

  <a id="reading-method-capi_9a401d3645173c02"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32587)

  **Форма вызова [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32587):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-191) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-55) · [LMX adapter: document.lm2:32580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32580)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f174fe0a00aa70e8).

  <a id="reading-method-capi_f174fe0a00aa70e8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32598)

  **Форма вызова [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32598):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  **Реализация через макрос:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-192) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-61) · [LMX adapter: document.lm2:32591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32591)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aa170241b3748787).

  <a id="reading-method-capi_aa170241b3748787"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32539)

  Установите атрибут заголовка

  **Форма вызова [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32539):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  **Реализация C:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-233)

  Источник: [html_table_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-227) · [html_table_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32531)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e7f265a2a9f1dc4).

  <a id="reading-method-capi_3e7f265a2a9f1dc4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32609)

  **Форма вызова [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32609):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  **Реализация через макрос:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-193) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-67) · [LMX adapter: document.lm2:32602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32602)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e081becaa0e2ce3b).

  <a id="reading-method-capi_e081becaa0e2ce3b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32620)

  **Форма вызова [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32620):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  **Реализация через макрос:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-194) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-73) · [LMX adapter: document.lm2:32613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32613)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7c9642e4723831b).

  <a id="reading-method-capi_e7c9642e4723831b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32631)

  **Форма вызова [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32631):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  **Реализация через макрос:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-195) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-79) · [LMX adapter: document.lm2:32624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32624)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34592fcfe5e17ddf).

  <a id="reading-method-capi_34592fcfe5e17ddf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32642)

  **Форма вызова [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32642):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  **Реализация через макрос:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-196) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-85) · [LMX adapter: document.lm2:32635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32635)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb8e3b130c8d8b36).

  <a id="reading-method-capi_cb8e3b130c8d8b36"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32653)

  **Форма вызова [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32653):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  **Реализация через макрос:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-197) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-91) · [LMX adapter: document.lm2:32646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32646)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8eda634145b9bc91).

  <a id="reading-method-capi_8eda634145b9bc91"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32552)

  Установите атрибут t_foot.

  **Форма вызова [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32552):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  **Реализация C:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-349)

  Источник: [html_table_element.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-344) · [html_table_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-37) · [LMX adapter: document.lm2:32544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32544)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5d850e5c0c7eb62e).

  <a id="reading-method-capi_5d850e5c0c7eb62e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32564)

  Установите атрибут t_head.

  **Форма вызова [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32564):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  **Реализация C:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-291)

  Источник: [html_table_element.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-285) · [html_table_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-31) · [LMX adapter: document.lm2:32556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32556)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0e37df86724cf993).

  <a id="reading-method-capi_0e37df86724cf993"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32664)

  **Форма вызова [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32664):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  **Реализация через макрос:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-198) · [тело макроса: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=ru#line-171)

  Источник: [html_table_element.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=ru#line-97) · [LMX adapter: document.lm2:32657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32657)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b730a65f92bf55cb).

  <a id="reading-method-capi_b730a65f92bf55cb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33066)

  Удалить строку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33066):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  **Реализация C:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-297)

  Источник: [html_tablesection_element.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-290) · [html_tablesection_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:33057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33057)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e3d4fee4b93ab51).

  <a id="reading-method-capi_4e3d4fee4b93ab51"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33153)

  **Форма вызова [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33153):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:33146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33146)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_20d7c17124f43f22).

  <a id="reading-method-capi_20d7c17124f43f22"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33175)

  **Форма вызова [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33175):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:33168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33168)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_986b151785d76786).

  <a id="reading-method-capi_986b151785d76786"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33164)

  **Форма вызова [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33164):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:33157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33157)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_43d5d72ddba8fd81).

  <a id="reading-method-capi_43d5d72ddba8fd81"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33141)

  Получить коллекцию строк

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33141):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  **Реализация C:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-214)

  Источник: [html_tablesection_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-207) · [html_tablesection_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:33132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33132)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93dd0a21d9ba0bc3).

  <a id="reading-method-capi_93dd0a21d9ba0bc3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33186)

  **Форма вызова [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33186):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-154)

  Источник: [html_tablesection_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:33179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33179)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8062387995cf464d).

  <a id="reading-method-capi_8062387995cf464d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33082)

  Вставить строку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33082):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  **Реализация C:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-230)

  Источник: [html_tablesection_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-223) · [html_tablesection_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:33071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33071)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e43615b82e8308ca).

  <a id="reading-method-capi_e43615b82e8308ca"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33094)

  **Форма вызова [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33094):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-190) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:33087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33087)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfed6a2cdfc1bd76).

  <a id="reading-method-capi_bfed6a2cdfc1bd76"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33116)

  **Форма вызова [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33116):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-191) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:33109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33109)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_73da1feecc841468).

  <a id="reading-method-capi_73da1feecc841468"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33105)

  **Форма вызова [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33105):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-192) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:33098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33098)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_97d0256dbb2d8e24).

  <a id="reading-method-capi_97d0256dbb2d8e24"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33127)

  **Форма вызова [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33127):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  **Реализация через макрос:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-193) · [тело макроса: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=ru#line-171)

  Источник: [html_tablesection_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33120)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a8f6ec26b6fe286b).

  <a id="reading-method-capi_a8f6ec26b6fe286b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Строки

| Аргументы | Назначение и использование |
| --- | --- |
| `table`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `cells`, `cell` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document.dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32883)

  Удалить ячейку по заданному index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32883):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-433)

  Источник: [html_tablerow_element.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-426) · [html_tablerow_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:32874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32874)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efa90f303973d442).

  <a id="reading-method-capi_efa90f303973d442"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33008)

  **Форма вызова [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33008):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:33001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33001)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2703fab552c3eea1).

  <a id="reading-method-capi_2703fab552c3eea1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33019)

  **Форма вызова [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33019):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:33012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33012)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7c424fe25c67c51b).

  <a id="reading-method-capi_7c424fe25c67c51b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32996)

  Получить коллекцию Cells

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32996):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  <a id="worked-capi_163e0611e5cfed46"></a>
  **Пример на LMX · `dom_html_table_row_element_get_cells`**

  Вызовем `dom_html_table_row_element_get_cells` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_row_element_get_cells(element cells)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-350)

  Источник: [html_tablerow_element.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-343) · [html_tablerow_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-56) · [LMX adapter: document.lm2:32987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_163e0611e5cfed46).

  <a id="reading-method-capi_163e0611e5cfed46"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33041)

  **Форма вызова [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33041):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33034)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_973a6ba63d42786e).

  <a id="reading-method-capi_973a6ba63d42786e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33030)

  **Форма вызова [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33030):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:33023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33023)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d69ec8086a80cf5).

  <a id="reading-method-capi_6d69ec8086a80cf5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32969)

  Получить index строки в логическом порядке

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32969):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  **Реализация C:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-203)

  Источник: [html_tablerow_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-196) · [html_tablerow_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:32960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32960)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50a83641e22ef8f6).

  <a id="reading-method-capi_50a83641e22ef8f6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32982)

  Получить index строки в ее разделе

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32982):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  **Реализация C:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-300)

  Источник: [html_tablerow_element.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-293) · [html_tablerow_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:32973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32973)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30c67cd5cb2e7ed8).

  <a id="reading-method-capi_30c67cd5cb2e7ed8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33052)

  **Форма вызова [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33052):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-153)

  Источник: [html_tablerow_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:33045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33045)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c15b3d51787e78c).

  <a id="reading-method-capi_5c15b3d51787e78c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32899)

  Вставить ячейку перед данным index

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32899):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  **Реализация C:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-366)

  Источник: [html_tablerow_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-359) · [html_tablerow_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-64) · [LMX adapter: document.lm2:32888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32888)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cddb5d3527342110).

  <a id="reading-method-capi_cddb5d3527342110"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32911)

  **Форма вызова [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32911):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-190) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:32904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32904)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_39e3b69f1ab564c9).

  <a id="reading-method-capi_39e3b69f1ab564c9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32922)

  **Форма вызова [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32922):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-191) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:32915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32915)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23a87d7bcefc3f20).

  <a id="reading-method-capi_23a87d7bcefc3f20"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32944)

  **Форма вызова [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32944):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-192) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:32937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32937)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6089a2411282165e).

  <a id="reading-method-capi_6089a2411282165e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32933)

  **Форма вызова [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32933):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-193) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:32926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32926)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde6fcf4f5237469).

  <a id="reading-method-capi_cde6fcf4f5237469"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32955)

  **Форма вызова [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32955):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  **Реализация через макрос:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-194) · [тело макроса: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=ru#line-170)

  Источник: [html_tablerow_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:32948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32948)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3a978eaa11178fc).

  <a id="reading-method-capi_a3a978eaa11178fc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Ячейки

| Аргументы | Назначение и использование |
| --- | --- |
| `table_cell`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document.dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32248)

  **Форма вызова [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32248):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:32241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32241)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7d350bfe7d4102a).

  <a id="reading-method-capi_a7d350bfe7d4102a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32259)

  **Форма вызова [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32259):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:32252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32252)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4cdfb9873347d45).

  <a id="reading-method-capi_f4cdfb9873347d45"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32270)

  **Форма вызова [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32270):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:32263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32263)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfe2b16d7c54f89e).

  <a id="reading-method-capi_bfe2b16d7c54f89e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32281)

  **Форма вызова [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32281):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:32274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32274)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17590f593e60a8ce).

  <a id="reading-method-capi_17590f593e60a8ce"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32073)

  Получите свойство cell_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32073):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  **Реализация C:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-207)

  Источник: [html_tablecell_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-200) · [html_tablecell_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:32064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36bb363bc8925b74).

  <a id="reading-method-capi_36bb363bc8925b74"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32303)

  **Форма вызова [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32303):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:32296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32296)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7f868f00aa2d40fb).

  <a id="reading-method-capi_7f868f00aa2d40fb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32292)

  **Форма вызова [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32292):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:32285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32285)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bfce7067d6a52461).

  <a id="reading-method-capi_bfce7067d6a52461"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32209)

  Получите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32209):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-266)

  Источник: [html_tablecell_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-259) · [html_tablecell_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-89) · [LMX adapter: document.lm2:32200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32200)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_123dd34c02f75b50).

  <a id="reading-method-capi_123dd34c02f75b50"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32314)

  **Форма вызова [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32314):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-59) · [LMX adapter: document.lm2:32307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32307)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cde79d56d0761f98).

  <a id="reading-method-capi_cde79d56d0761f98"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32325)

  **Форма вызова [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32325):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-65) · [LMX adapter: document.lm2:32318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_54a6e7774694bb5b).

  <a id="reading-method-capi_54a6e7774694bb5b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32236)

  Получите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32236):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-322)

  Источник: [html_tablecell_element.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-315) · [html_tablecell_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-101) · [LMX adapter: document.lm2:32227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32227)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f0d2eda9a8362ba).

  <a id="reading-method-capi_8f0d2eda9a8362ba"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32222)

  Получите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32222):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-294)

  Источник: [html_tablecell_element.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-287) · [html_tablecell_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-95) · [LMX adapter: document.lm2:32213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32213)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b2ddcda1f3bd3ea).

  <a id="reading-method-capi_2b2ddcda1f3bd3ea"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32336)

  **Форма вызова [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32336):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-71) · [LMX adapter: document.lm2:32329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32329)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_81c0fa5bb5b7616e).

  <a id="reading-method-capi_81c0fa5bb5b7616e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32347)

  **Форма вызова [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32347):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-77) · [LMX adapter: document.lm2:32340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32340)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_951da6b1e9efd2ef).

  <a id="reading-method-capi_951da6b1e9efd2ef"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32358)

  **Форма вызова [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32358):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  <a id="worked-capi_86a09224c66186af"></a>
  **Пример на LMX · `dom_html_table_cell_element_get_width`**

  Вызовем `dom_html_table_cell_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_cell_element_get_width(table_cell width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-151)

  Источник: [html_tablecell_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-83) · [LMX adapter: document.lm2:32351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32351)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_86a09224c66186af).

  <a id="reading-method-capi_86a09224c66186af"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32085)

  **Форма вызова [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32085):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-188) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:32078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32078)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16251a62351470e8).

  <a id="reading-method-capi_16251a62351470e8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32096)

  **Форма вызова [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32096):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-189) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:32089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32089)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_761932a50f00ae73).

  <a id="reading-method-capi_761932a50f00ae73"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32107)

  **Форма вызова [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32107):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-190) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:32100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32100)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b363352cd55f243).

  <a id="reading-method-capi_4b363352cd55f243"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32118)

  **Форма вызова [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32118):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-191) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:32111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd55cbd896cf7ec8).

  <a id="reading-method-capi_cd55cbd896cf7ec8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32140)

  **Форма вызова [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32140):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-192) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:32133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32133)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c10295c2f1675b29).

  <a id="reading-method-capi_c10295c2f1675b29"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32129)

  **Форма вызова [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32129):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-193) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-56) · [LMX adapter: document.lm2:32122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32122)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13906546941367b8).

  <a id="reading-method-capi_13906546941367b8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32032)

  Установите свойство col_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32032):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  **Реализация C:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-280)

  Источник: [html_tablecell_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-273) · [html_tablecell_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-92) · [LMX adapter: document.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32023)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_159b4f81ac0ba10a).

  <a id="reading-method-capi_159b4f81ac0ba10a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32151)

  **Форма вызова [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32151):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-194) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-62) · [LMX adapter: document.lm2:32144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_370080f7cec285e7).

  <a id="reading-method-capi_370080f7cec285e7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32162)

  **Форма вызова [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32162):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-195) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-68) · [LMX adapter: document.lm2:32155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e85be3f2f20ce6e9).

  <a id="reading-method-capi_e85be3f2f20ce6e9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32059)

  Установите свойство no_wrap.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32059):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  **Реализация C:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-336)

  Источник: [html_tablecell_element.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-329) · [html_tablecell_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-104) · [LMX adapter: document.lm2:32050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32050)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf6e827514eb137c).

  <a id="reading-method-capi_cf6e827514eb137c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32045)

  Установите свойство row_span.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32045):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  **Реализация C:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-308)

  Источник: [html_tablecell_element.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-301) · [html_tablecell_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-98) · [LMX adapter: document.lm2:32036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32036)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_be8b498e7419e589).

  <a id="reading-method-capi_be8b498e7419e589"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32173)

  **Форма вызова [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32173):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-196) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-74) · [LMX adapter: document.lm2:32166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32166)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df498e9ac430510c).

  <a id="reading-method-capi_df498e9ac430510c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32184)

  **Форма вызова [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32184):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-197) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-80) · [LMX adapter: document.lm2:32177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8297dd3719a733f4).

  <a id="reading-method-capi_8297dd3719a733f4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32195)

  **Форма вызова [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32195):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  **Реализация через макрос:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-198) · [тело макроса: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=ru#line-168)

  Источник: [html_tablecell_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=ru#line-86) · [LMX adapter: document.lm2:32188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32188)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c29e0f4cf591fcf).

  <a id="reading-method-capi_0c29e0f4cf591fcf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Столбцы и группы столбцов

| Аргументы | Назначение и использование |
| --- | --- |
| `table_col` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document.dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32439)

  **Форма вызова [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32439):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:32432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32432)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf086ae0d6395a37).

  <a id="reading-method-capi_cf086ae0d6395a37"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32461)

  **Форма вызова [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32461):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:32454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32454)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c188e2f953473ffa).

  <a id="reading-method-capi_c188e2f953473ffa"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32450)

  **Форма вызова [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32450):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:32443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1a97c9144dca986).

  <a id="reading-method-capi_d1a97c9144dca986"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32427)

  Получить свойство ширины

  **Форма вызова [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32427):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-92)

  Источник: [html_tablecol_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-87) · [html_tablecol_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:32419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32419)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4be38122f1e9ea17).

  <a id="reading-method-capi_4be38122f1e9ea17"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32472)

  **Форма вызова [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32472):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:32465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32465)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_34a9e439966816da).

  <a id="reading-method-capi_34a9e439966816da"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32483)

  **Форма вызова [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32483):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  <a id="worked-capi_08845ddee151fd97"></a>
  **Пример на LMX · `dom_html_table_col_element_get_width`**

  Вызовем `dom_html_table_col_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_col_element_get_width(table_col width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-174)

  Источник: [html_tablecol_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:32476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32476)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08845ddee151fd97).

  <a id="reading-method-capi_08845ddee151fd97"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32370)

  **Форма вызова [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32370):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-210) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:32363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32363)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24f7aa8afa3d9984).

  <a id="reading-method-capi_24f7aa8afa3d9984"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32392)

  **Форма вызова [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32392):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-211) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:32385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32385)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7138dffad50a6383).

  <a id="reading-method-capi_7138dffad50a6383"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32381)

  **Форма вызова [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32381):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-212) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:32374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32374)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b1e2d6f4ee2d606).

  <a id="reading-method-capi_2b1e2d6f4ee2d606"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32496)

  Установите свойство ширины

  **Форма вызова [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32496):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  **Реализация C:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-104)

  Источник: [html_tablecol_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-99) · [html_tablecol_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:32488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_35be6466d55cf723).

  <a id="reading-method-capi_35be6466d55cf723"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32403)

  **Форма вызова [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32403):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-213) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:32396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32396)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ae555027d82ab74).

  <a id="reading-method-capi_7ae555027d82ab74"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32414)

  **Форма вызова [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32414):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  **Реализация через макрос:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-214) · [тело макроса: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=ru#line-191)

  Источник: [html_tablecol_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:32407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32407)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ee5c98835baa2ed1).

  <a id="reading-method-capi_ee5c98835baa2ed1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
