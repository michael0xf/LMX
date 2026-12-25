# Формы и элементы ввода

Формы и элементы ввода — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.dom`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-forms"></a>
## Формы и элементы ввода

Элементы формы хранят значение, состояние выбора и доступность. Input, select, textarea и button имеют собственные наборы свойств; get читает свойство, set изменяет его.

### Формы и их параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `col`, `len` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document.dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28523)

  **Форма вызова [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28523):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:28516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28516)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf7f068a88a7bdf1).

  <a id="reading-method-capi_cf7f068a88a7bdf1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28534)

  **Форма вызова [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28534):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:28527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28527)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_511731d00cf621d7).

  <a id="reading-method-capi_511731d00cf621d7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28581)

  Получите элементы управления формой под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28581):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  **Реализация C:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-169)

  Источник: [html_form_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-162) · [html_form_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:28572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28572)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1687bde682a20db7).

  <a id="reading-method-capi_1687bde682a20db7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28545)

  **Форма вызова [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28545):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:28538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28538)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb84e603a43c6775).

  <a id="reading-method-capi_bb84e603a43c6775"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28595)

  Получить количество элементов управления формы под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28595):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  <a id="worked-capi_28592d1167b2e5cd"></a>
  **Пример на LMX · `dom_html_form_element_get_length`**

  Вызовем `dom_html_form_element_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_form_element_get_length(ele len)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-189)

  Источник: [html_form_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-182) · [html_form_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28586)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28592d1167b2e5cd).

  <a id="reading-method-capi_28592d1167b2e5cd"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28556)

  **Форма вызова [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28556):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:28549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28549)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_de9e437feb9669e9).

  <a id="reading-method-capi_de9e437feb9669e9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28567)

  **Форма вызова [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28567):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:28560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28560)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_748cf4e2c7674602).

  <a id="reading-method-capi_748cf4e2c7674602"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L35724)

  Сбросить эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L35724):**

  ```lm2
  document.dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  **Реализация C:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-281)

  Источник: [html_form_element.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-275) · [html_form_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:35717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35717)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4caa5f9232517cf).

  <a id="reading-method-capi_a4caa5f9232517cf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28467)

  **Форма вызова [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28467):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:28460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28460)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c246d2a418376b82).

  <a id="reading-method-capi_c246d2a418376b82"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28478)

  **Форма вызова [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28478):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:28471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28471)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85ae3ed7f4bade9e).

  <a id="reading-method-capi_85ae3ed7f4bade9e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28489)

  **Форма вызова [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28489):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:28482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28482)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdae01e628c791).

  <a id="reading-method-capi_7cbdae01e628c791"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28500)

  **Форма вызова [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28500):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:28493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28493)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_149d134424d6c3e6).

  <a id="reading-method-capi_149d134424d6c3e6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28511)

  **Форма вызова [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28511):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28504)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9abb2c28aa279855).

  <a id="reading-method-capi_9abb2c28aa279855"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L35731)

  Отправьте эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L35731):**

  ```lm2
  document.dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  **Реализация C:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-259)

  Источник: [html_form_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-253) · [html_form_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:35717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35717)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c78042ced323cd5e).

  <a id="reading-method-capi_c78042ced323cd5e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Input и button

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `button`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `form`, `type`, `default_value` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document.dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27985)

  **Форма вызова [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27985):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:27978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27978)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60208146b16e27cc).

  <a id="reading-method-capi_60208146b16e27cc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27961)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27961):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  **Реализация C:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-99)

  Источник: [html_button_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-92) · [html_button_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:27952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4dae1c164648a04e).

  <a id="reading-method-capi_4dae1c164648a04e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27973)

  **Форма вызова [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27973):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  **Реализация C:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-243)

  Источник: [html_button_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:27966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27966)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_539bd056c605830e).

  <a id="reading-method-capi_539bd056c605830e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27996)

  **Форма вызова [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27996):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:27989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27989)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11e5d54dbb4f8cb7).

  <a id="reading-method-capi_11e5d54dbb4f8cb7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27947)

  **Форма вызова [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27947):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  **Реализация C:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-229)

  Источник: [html_button_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:27940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27940)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08c336c79b821f00).

  <a id="reading-method-capi_08c336c79b821f00"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28007)

  **Форма вызова [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28007):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  **Реализация через макрос:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-226) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:28000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28000)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f20f751dc5fc6f32).

  <a id="reading-method-capi_f20f751dc5fc6f32"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28018)

  **Форма вызова [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28018):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:28011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4949959d8f9c6872).

  <a id="reading-method-capi_4949959d8f9c6872"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27913)

  **Форма вызова [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27913):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:27906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27906)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b16a01033af5df4).

  <a id="reading-method-capi_4b16a01033af5df4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27901)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27901):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  **Реализация C:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-113)

  Источник: [html_button_element.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-106) · [html_button_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:27892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27892)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e5d19e4905587996).

  <a id="reading-method-capi_e5d19e4905587996"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27924)

  **Форма вызова [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27924):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:27917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27917)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5ea35bc137f167ca).

  <a id="reading-method-capi_5ea35bc137f167ca"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28030)

  **Форма вызова [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28030):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  **Реализация C:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-236)

  Источник: [html_button_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:28023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28023)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5459ca240bfbbb7e).

  <a id="reading-method-capi_5459ca240bfbbb7e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27935)

  **Форма вызова [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27935):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:27928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27928)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d57456a6152ba3e).

  <a id="reading-method-capi_8d57456a6152ba3e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35743)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35743):**

  ```lm2
  document.dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  **Реализация C:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-469)

  Источник: [html_input_element.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-463) · [html_input_element.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-122) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35736)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55465c380e16d950).

  <a id="reading-method-capi_55465c380e16d950"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L35750)

  Нажмите на этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L35750):**

  ```lm2
  document.dom\libdom\dom_html_input_element_click(input_ele)
  ```

  **Реализация C:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-529)

  Источник: [html_input_element.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-523) · [html_input_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-125) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35736)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5814ba39534c6c3).

  <a id="reading-method-capi_f5814ba39534c6c3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35757)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35757):**

  ```lm2
  document.dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  **Реализация C:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-489)

  Источник: [html_input_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-483) · [html_input_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-123) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35736)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6786063f49a1ee52).

  <a id="reading-method-capi_6786063f49a1ee52"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29751)

  **Форма вызова [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29751):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:29744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29744)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ca57ad5a28fb272).

  <a id="reading-method-capi_7ca57ad5a28fb272"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29762)

  **Форма вызова [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29762):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:29755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29755)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7153e33a136344b7).

  <a id="reading-method-capi_7153e33a136344b7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29773)

  **Форма вызова [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29773):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:29766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29766)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_390a8211bc3367d0).

  <a id="reading-method-capi_390a8211bc3367d0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29784)

  **Форма вызова [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29784):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:29777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29777)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_18f02fae6dd59242).

  <a id="reading-method-capi_18f02fae6dd59242"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29688)

  Получить проверенное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29688):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  **Реализация C:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-166)

  Источник: [html_input_element.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-159) · [html_input_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-59) · [LMX adapter: document.lm2:29679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29679)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_382893322c54de57).

  <a id="reading-method-capi_382893322c54de57"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29701)

  Получите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29701):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  **Реализация C:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-239)

  Источник: [html_input_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-232) · [html_input_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:29692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29692)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d67032cc2a46a01).

  <a id="reading-method-capi_6d67032cc2a46a01"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29797)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29797):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  **Реализация C:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-199)

  Источник: [html_input_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-192) · [html_input_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:29788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29788)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fda0491e39f2897).

  <a id="reading-method-capi_7fda0491e39f2897"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29714)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29714):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  **Реализация C:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-110)

  Источник: [html_input_element.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-103) · [html_input_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-65) · [LMX adapter: document.lm2:29705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29705)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cd56a0038463e07).

  <a id="reading-method-capi_2cd56a0038463e07"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29739)

  **Форма вызова [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29739):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  **Реализация C:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-444)

  Источник: [html_input_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:29732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d3f24070fdf8bbb).

  <a id="reading-method-capi_0d3f24070fdf8bbb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29663)

  **Форма вызова [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29663):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  **Реализация C:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-430)

  Источник: [html_input_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-71) · [LMX adapter: document.lm2:29656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29656)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8b4940db58b1269).

  <a id="reading-method-capi_b8b4940db58b1269"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29808)

  **Форма вызова [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29808):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-77) · [LMX adapter: document.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29801)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9c637c65ca4e62b).

  <a id="reading-method-capi_e9c637c65ca4e62b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29727)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29727):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  **Реализация C:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-138)

  Источник: [html_input_element.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-131) · [html_input_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-83) · [LMX adapter: document.lm2:29718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29718)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ede9d40d39a46322).

  <a id="reading-method-capi_ede9d40d39a46322"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29651)

  **Форма вызова [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29651):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  **Реализация C:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-403)

  Источник: [html_input_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-89) · [LMX adapter: document.lm2:29644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29644)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebd2ef10d7ef2f3d).

  <a id="reading-method-capi_ebd2ef10d7ef2f3d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29819)

  **Форма вызова [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29819):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-95) · [LMX adapter: document.lm2:29812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29812)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6c7d45c526673c73).

  <a id="reading-method-capi_6c7d45c526673c73"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29674)

  **Форма вызова [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29674):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  **Реализация C:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-416)

  Источник: [html_input_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-101) · [LMX adapter: document.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_722e2265af08847f).

  <a id="reading-method-capi_722e2265af08847f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29830)

  **Форма вызова [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29830):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  **Реализация через макрос:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-399) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-107) · [LMX adapter: document.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29823)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8455057e974dcab1).

  <a id="reading-method-capi_8455057e974dcab1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29841)

  **Форма вызова [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29841):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-110) · [LMX adapter: document.lm2:29834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29834)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_401414b6842cf83e).

  <a id="reading-method-capi_401414b6842cf83e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29852)

  **Форма вызова [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29852):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-116) · [LMX adapter: document.lm2:29845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29845)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ef69e3801d2bf568).

  <a id="reading-method-capi_ef69e3801d2bf568"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L35764)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L35764):**

  ```lm2
  document.dom\libdom\dom_html_input_element_select(input_ele)
  ```

  **Реализация C:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-509)

  Источник: [html_input_element.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-503) · [html_input_element.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-124) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35736)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cdcd96195f1c242).

  <a id="reading-method-capi_0cdcd96195f1c242"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29549)

  **Форма вызова [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29549):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:29542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29542)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_676c5496b7514b67).

  <a id="reading-method-capi_676c5496b7514b67"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29560)

  **Форма вызова [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29560):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:29553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d7faa55b8e6f22).

  <a id="reading-method-capi_36d7faa55b8e6f22"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29571)

  **Форма вызова [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29571):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:29564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29564)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_482d13d40748a60b).

  <a id="reading-method-capi_482d13d40748a60b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29582)

  **Форма вызова [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29582):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-56) · [LMX adapter: document.lm2:29575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29575)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d966aa62c648f77).

  <a id="reading-method-capi_6d966aa62c648f77"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29498)

  Установить проверенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29498):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  **Реализация C:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-185)

  Источник: [html_input_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-178) · [html_input_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-62) · [LMX adapter: document.lm2:29489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29489)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2425e0d08692d18a).

  <a id="reading-method-capi_2425e0d08692d18a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29511)

  Установите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29511):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  **Реализация C:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-254)

  Источник: [html_input_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-247) · [html_input_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:29502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29502)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2ec129e88aa6052e).

  <a id="reading-method-capi_2ec129e88aa6052e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29595)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29595):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  **Реализация C:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-217)

  Источник: [html_input_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-210) · [html_input_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:29586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29586)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f4bc41b617746d9).

  <a id="reading-method-capi_8f4bc41b617746d9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29524)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29524):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  **Реализация C:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-124)

  Источник: [html_input_element.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-117) · [html_input_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-68) · [LMX adapter: document.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_931ef66083aee89a).

  <a id="reading-method-capi_931ef66083aee89a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29864)

  **Форма вызова [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29864):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  **Реализация C:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-437)

  Источник: [html_input_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-74) · [LMX adapter: document.lm2:29857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29857)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4758bbbf1a5d2fb2).

  <a id="reading-method-capi_4758bbbf1a5d2fb2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29606)

  **Форма вызова [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29606):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-80) · [LMX adapter: document.lm2:29599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29599)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b902b24ebb479cfd).

  <a id="reading-method-capi_b902b24ebb479cfd"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29537)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29537):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  **Реализация C:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-152)

  Источник: [html_input_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-145) · [html_input_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-86) · [LMX adapter: document.lm2:29528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29528)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33674863fbfd973e).

  <a id="reading-method-capi_33674863fbfd973e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29484)

  **Форма вызова [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29484):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  <a id="worked-capi_d638dec61d6b0114"></a>
  **Пример на LMX · `dom_html_input_element_set_size`**

  Вызовем `dom_html_input_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_input_element_set_size(input size)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-410)

  Источник: [html_input_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-92) · [LMX adapter: document.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29477)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d638dec61d6b0114).

  <a id="reading-method-capi_d638dec61d6b0114"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29617)

  **Форма вызова [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29617):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-98) · [LMX adapter: document.lm2:29610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29610)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b69e9358d3491e7).

  <a id="reading-method-capi_8b69e9358d3491e7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29875)

  **Форма вызова [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29875):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  **Реализация C:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-423)

  Источник: [html_input_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-104) · [LMX adapter: document.lm2:29868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29868)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_801c60260a23a4a3).

  <a id="reading-method-capi_801c60260a23a4a3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29628)

  **Форма вызова [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29628):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-113) · [LMX adapter: document.lm2:29621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29621)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b16655879bbcc0ce).

  <a id="reading-method-capi_b16655879bbcc0ce"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29639)

  **Форма вызова [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29639):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-119) · [LMX adapter: document.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3eeed90a8ad2a9a5).

  <a id="reading-method-capi_3eeed90a8ad2a9a5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Выбор из списка

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name`, `text` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `value`, `form`, `name`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document.dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31892)

  function

  **Форма вызова [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31892):**

  ```lm2
  document.dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  **Реализация C:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-637)

  Источник: [html_select_element.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-636) · [html_select_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:31882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31882)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0dbb77b8862760f5).

  <a id="reading-method-capi_0dbb77b8862760f5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31877)

  Коллекция элементов OPTION этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31877):**

  ```lm2
  document.dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  **Реализация C:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-483)

  Источник: [html_select_element.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-476) · [html_select_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-43) · [LMX adapter: document.lm2:31868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31868)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30e61df7138c4ddc).

  <a id="reading-method-capi_30e61df7138c4ddc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Форма вызова `dom_html_opt_group_element_get_form`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [html_opt_group_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-18) · [Описание LMX: netsurf_extra_libdom.lmx:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libdom.lmx&lang=ru#line-927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddccbd493f1616c9).

  <a id="reading-method-capi_ddccbd493f1616c9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31119)

  Получите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31119):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  **Реализация C:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-130)

  Источник: [html_option_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-123) · [html_option_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:31110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6064da74e61ddc54).

  <a id="reading-method-capi_6064da74e61ddc54"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31132)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31132):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  **Реализация C:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-281)

  Источник: [html_option_element.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-274) · [html_option_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:31123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31123)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_953bb1c777e43382).

  <a id="reading-method-capi_953bb1c777e43382"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31158)

  Публичные API

  **Форма вызова [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31158):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  **Реализация C:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-95)

  Источник: [html_option_element.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-93) · [html_option_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:31150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28613e4d7584f674).

  <a id="reading-method-capi_28613e4d7584f674"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31105)

  Получите index этой опции в ее родительском элементе.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31105):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  **Реализация C:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-255)

  Источник: [html_option_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-248) · [html_option_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31096)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5a177184d7d8e78).

  <a id="reading-method-capi_c5a177184d7d8e78"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31172)

  Получить свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31172):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  **Реализация C:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-309)

  Источник: [html_option_element.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-302) · [html_option_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:31163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31163)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f37746753c57f07e).

  <a id="reading-method-capi_f37746753c57f07e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L31145)

  Получить выбранную недвижимость

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L31145):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  **Реализация C:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-345)

  Источник: [html_option_element.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-338) · [html_option_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31136)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e42eb4232eee980).

  <a id="reading-method-capi_6e42eb4232eee980"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31185)

  Получить текст, содержащийся в опции

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31185):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  **Реализация C:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-241)

  Источник: [html_option_element.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-234) · [html_option_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:31176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31176)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fc27b625ad228843).

  <a id="reading-method-capi_fc27b625ad228843"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31198)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31198):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  **Реализация C:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-373)

  Источник: [html_option_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-366) · [html_option_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:31189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31189)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebb5b5fc905c9d34).

  <a id="reading-method-capi_ebb5b5fc905c9d34"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31038)

  Установите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31038):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  **Реализация C:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-145)

  Источник: [html_option_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-138) · [html_option_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:31029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31029)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df040ba60c044e13).

  <a id="reading-method-capi_df040ba60c044e13"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31051)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31051):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  **Реализация C:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-295)

  Источник: [html_option_element.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-288) · [html_option_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:31042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31042)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd1ee1bc775e5e4f).

  <a id="reading-method-capi_fd1ee1bc775e5e4f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31078)

  Установите свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31078):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  **Реализация C:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-327)

  Источник: [html_option_element.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-320) · [html_option_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:31069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31069)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4eee432c9262df7).

  <a id="reading-method-capi_a4eee432c9262df7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31064)

  Установить выбранное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31064):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  **Реализация C:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-359)

  Источник: [html_option_element.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-352) · [html_option_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:31055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31055)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19b85361600d53a0).

  <a id="reading-method-capi_19b85361600d53a0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31091)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31091):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  **Реализация C:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-402)

  Источник: [html_option_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-395) · [html_option_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:31082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31082)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e97334399bfadd4).

  <a id="reading-method-capi_3e97334399bfadd4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L31228)

  Получите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L31228):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  **Реализация C:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-97)

  Источник: [html_options_collection.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-90) · [html_options_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-18) · [LMX adapter: document.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31219)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9cd26c0e24f905c).

  <a id="reading-method-capi_b9cd26c0e24f905c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L31258)

  Получить узел с определенным index

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L31258):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  **Реализация C:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-128)

  Источник: [html_options_collection.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-120) · [html_options_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-22) · [LMX adapter: document.lm2:31247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31247)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc58562932d9a07).

  <a id="reading-method-capi_efc58562932d9a07"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L31214)

  Получить узел в коллекции по имени

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L31214):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  **Реализация C:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-142)

  Источник: [html_options_collection.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-134) · [html_options_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-25) · [LMX adapter: document.lm2:31203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_01728e8500111ac8).

  <a id="reading-method-capi_01728e8500111ac8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35774)

  Запросить ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35774):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  col object коллекции

  </details>

  **Реализация C:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-219)

  Источник: [html_options_collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-214) · [html_options_collection.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-29) · [LMX adapter: document.lm2:35769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35769)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d182eee94abb5bfe).

  <a id="reading-method-capi_d182eee94abb5bfe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L31242)

  Установите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L31242):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  **Реализация C:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-110)

  Источник: [html_options_collection.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-103) · [html_options_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-20) · [LMX adapter: document.lm2:31233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31233)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f4baafd8a6c2be).

  <a id="reading-method-capi_f2f4baafd8a6c2be"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35780)

  Выпустите ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35780):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  col object коллекции

  </details>

  **Реализация C:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-232)

  Источник: [html_options_collection.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-227) · [html_options_collection.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-30) · [LMX adapter: document.lm2:35769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35769)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c8e692e399103c1).

  <a id="reading-method-capi_1c8e692e399103c1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35974)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35974):**

  ```lm2
  document.dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  **Реализация C:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-693)

  Источник: [html_select_element.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-687) · [html_select_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-84) · [LMX adapter: document.lm2:35967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35967)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ae2fef6cdc3bf79b).

  <a id="reading-method-capi_ae2fef6cdc3bf79b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35981)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35981):**

  ```lm2
  document.dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  **Реализация C:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-713)

  Источник: [html_select_element.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-707) · [html_select_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-85) · [LMX adapter: document.lm2:35967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35967)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bff1061d97c5f181).

  <a id="reading-method-capi_bff1061d97c5f181"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31796)

  Отключен ли этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31796):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-497)

  Источник: [html_select_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-490) · [html_select_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:31787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31787)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f6e2d958cf0e1ec0).

  <a id="reading-method-capi_f6e2d958cf0e1ec0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31823)

  Получить форму, связанную с выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31823):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-465)

  Источник: [html_select_element.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-458) · [html_select_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-40) · [LMX adapter: document.lm2:31814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31814)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2700b8990220d450).

  <a id="reading-method-capi_2700b8990220d450"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31906)

  Получить количество опций в этом элементе выбора

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31906):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  **Реализация C:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-423)

  Источник: [html_select_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-416) · [html_select_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:31897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31897)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7dab384888552642).

  <a id="reading-method-capi_7dab384888552642"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31809)

  Может ли этот элемент быть выбран несколько раз

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31809):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  **Реализация C:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-525)

  Источник: [html_select_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-518) · [html_select_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-55) · [LMX adapter: document.lm2:31800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31800)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40ba97213a57e3).

  <a id="reading-method-capi_8a40ba97213a57e3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31837)

  Получить свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31837):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  **Реализация C:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-553)

  Источник: [html_select_element.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-546) · [html_select_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:31828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31828)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_dbd2c5732153f61c).

  <a id="reading-method-capi_dbd2c5732153f61c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31756)

  Получить порядковый index выбранного варианта

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31756):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-206)

  Источник: [html_select_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-199) · [html_select_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:31747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31747)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2db8606d1ad09627).

  <a id="reading-method-capi_2db8606d1ad09627"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31769)

  Получить свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31769):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  **Реализация C:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-586)

  Источник: [html_select_element.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-579) · [html_select_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-65) · [LMX adapter: document.lm2:31760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31760)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2f7aac0e6793d12e).

  <a id="reading-method-capi_2f7aac0e6793d12e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31782)

  Получить свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31782):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  **Реализация C:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-614)

  Источник: [html_select_element.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-607) · [html_select_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-70) · [LMX adapter: document.lm2:31773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31773)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c3174129deb0c8f).

  <a id="reading-method-capi_9c3174129deb0c8f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31850)

  Получить type управления выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31850):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  **Реализация C:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-180)

  Источник: [html_select_element.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-173) · [html_select_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:31841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31841)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4f5fb370fb547a6).

  <a id="reading-method-capi_e4f5fb370fb547a6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31863)

  Получить значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31863):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  **Реализация C:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-303)

  Источник: [html_select_element.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-296) · [html_select_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:31854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31854)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b009e187169dd64).

  <a id="reading-method-capi_7b009e187169dd64"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31654)

  **Форма вызова [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31654):**

  ```lm2
  document.dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-650)

  Источник: [html_select_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-82) · [LMX adapter: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1c90ccabe7672af).

  <a id="reading-method-capi_f1c90ccabe7672af"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31702)

  Установить отключенный статус этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31702):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-511)

  Источник: [html_select_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-504) · [html_select_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-52) · [LMX adapter: document.lm2:31693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31693)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_313f2d68462bba87).

  <a id="reading-method-capi_313f2d68462bba87"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31920)

  Установите количество опций в этом элементе выбора

  **Результат:** DOM_NOT_SUPPORTED_ERR.

  todo: как быть с установкой длины object дочерних опций?

  **Форма вызова [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31920):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  **Реализация C:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-449)

  Источник: [html_select_element.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-440) · [html_select_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-37) · [LMX adapter: document.lm2:31911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31911)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9459654aa2d4df38).

  <a id="reading-method-capi_9459654aa2d4df38"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31715)

  Установите, может ли этот элемент быть выбран несколько раз.

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31715):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  **Реализация C:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-539)

  Источник: [html_select_element.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-532) · [html_select_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:31706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31706)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aca48347373e92de).

  <a id="reading-method-capi_aca48347373e92de"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31729)

  Установите свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31729):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  **Реализация C:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-569)

  Источник: [html_select_element.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-562) · [html_select_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-62) · [LMX adapter: document.lm2:31720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31720)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_013cd27fd0d87091).

  <a id="reading-method-capi_013cd27fd0d87091"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31662)

  Установить порядковый index выбранной опции

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31662):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-264)

  Источник: [html_select_element.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-257) · [html_select_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_687b7f7b915f167a).

  <a id="reading-method-capi_687b7f7b915f167a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31675)

  Установите свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31675):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  <a id="worked-capi_3d4d14ddae1d214d"></a>
  **Пример на LMX · `dom_html_select_element_set_size`**

  Вызовем `dom_html_select_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_select_element_set_size(ele size)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-600)

  Источник: [html_select_element.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-593) · [html_select_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-67) · [LMX adapter: document.lm2:31666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31666)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d4d14ddae1d214d).

  <a id="reading-method-capi_3d4d14ddae1d214d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31688)

  Установите свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31688):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  **Реализация C:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-628)

  Источник: [html_select_element.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-621) · [html_select_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-72) · [LMX adapter: document.lm2:31679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31679)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50893561f482bab5).

  <a id="reading-method-capi_50893561f482bab5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31742)

  Установите значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31742):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  **Реализация C:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-363)

  Источник: [html_select_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-356) · [html_select_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:31733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31733)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63bb3f731f5c16d9).

  <a id="reading-method-capi_63bb3f731f5c16d9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Многострочный текст

| Аргументы | Назначение и использование |
| --- | --- |
| `text_area`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `default_value`, `form`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document.dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35818)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35818):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-470)

  Источник: [html_text_area_element.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-464) · [html_text_area_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-78) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35811)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5834803e39f58b3d).

  <a id="reading-method-capi_5834803e39f58b3d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35825)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35825):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-490)

  Источник: [html_text_area_element.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-484) · [html_text_area_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-79) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35811)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_58fa931c5f79750b).

  <a id="reading-method-capi_58fa931c5f79750b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33347)

  **Форма вызова [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33347):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:33340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33340)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a4c98494b4f54d1).

  <a id="reading-method-capi_3a4c98494b4f54d1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33274)

  **Форма вызова [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33274):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  **Реализация C:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-417)

  Источник: [html_text_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:33267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33267)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5b12ee2bdf69728).

  <a id="reading-method-capi_c5b12ee2bdf69728"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33360)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33360):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  **Реализация C:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-171)

  Источник: [html_text_area_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-164) · [html_text_area_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:33351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33351)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e6ccc14cba74d18b).

  <a id="reading-method-capi_e6ccc14cba74d18b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33310)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33310):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  **Реализация C:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-115)

  Источник: [html_text_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-108) · [html_text_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:33301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33301)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_849548b24122d699).

  <a id="reading-method-capi_849548b24122d699"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33335)

  **Форма вызова [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33335):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  **Реализация C:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-445)

  Источник: [html_text_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:33328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33328)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e0f4f75a52870ea2).

  <a id="reading-method-capi_e0f4f75a52870ea2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33371)

  **Форма вызова [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33371):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33364)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2aadcf3288c98bc1).

  <a id="reading-method-capi_2aadcf3288c98bc1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L33323)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L33323):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  **Реализация C:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-143)

  Источник: [html_text_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-136) · [html_text_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:33314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33314)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1dffd820ec8353b1).

  <a id="reading-method-capi_1dffd820ec8353b1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33285)

  **Форма вызова [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33285):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  <a id="worked-capi_f87ca8e1ec325103"></a>
  **Пример на LMX · `dom_html_text_area_element_get_rows`**

  Вызовем `dom_html_text_area_element_get_rows` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_text_area_element_get_rows(text_area rows)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-431)

  Источник: [html_text_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:33278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33278)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f87ca8e1ec325103).

  <a id="reading-method-capi_f87ca8e1ec325103"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33296)

  **Форма вызова [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33296):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  **Реализация C:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-403)

  Источник: [html_text_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:33289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33289)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a15595e2059bbaa).

  <a id="reading-method-capi_9a15595e2059bbaa"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33382)

  **Форма вызова [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33382):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  **Реализация C:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-391)

  Источник: [html_text_area_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-69) · [LMX adapter: document.lm2:33375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33375)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff68915e4fa87800).

  <a id="reading-method-capi_ff68915e4fa87800"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33395)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33395):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  **Реализация C:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-221)

  Источник: [html_text_area_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-214) · [html_text_area_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-72) · [LMX adapter: document.lm2:33386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33386)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08a066ac532aea5a).

  <a id="reading-method-capi_08a066ac532aea5a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L35832)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L35832):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-510)

  Источник: [html_text_area_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-504) · [html_text_area_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-80) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35811)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1ba941f6b32a98c).

  <a id="reading-method-capi_d1ba941f6b32a98c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33225)

  **Форма вызова [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33225):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:33218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33218)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3ced66a9ef5ea515).

  <a id="reading-method-capi_3ced66a9ef5ea515"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L33407)

  **Форма вызова [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L33407):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  **Реализация C:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-424)

  Источник: [html_text_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:33400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33400)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2671760ae9a61793).

  <a id="reading-method-capi_2671760ae9a61793"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L33238)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L33238):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  **Реализация C:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-199)

  Источник: [html_text_area_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-192) · [html_text_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:33229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33229)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebf24f00a2147ff0).

  <a id="reading-method-capi_ebf24f00a2147ff0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33200)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33200):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  **Реализация C:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-129)

  Источник: [html_text_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-122) · [html_text_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:33191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db061440ab21df20).

  <a id="reading-method-capi_db061440ab21df20"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33249)

  **Форма вызова [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33249):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:33242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33242)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5fd45fda6412908).

  <a id="reading-method-capi_f5fd45fda6412908"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L33213)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L33213):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  **Реализация C:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-157)

  Источник: [html_text_area_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-150) · [html_text_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:33204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33204)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9063d959d5bb97d8).

  <a id="reading-method-capi_9063d959d5bb97d8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L33418)

  **Форма вызова [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L33418):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  **Реализация C:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-438)

  Источник: [html_text_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33411)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49fdcdefee9fc2d4).

  <a id="reading-method-capi_49fdcdefee9fc2d4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33429)

  **Форма вызова [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33429):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  **Реализация C:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-410)

  Источник: [html_text_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:33422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b867f43a4314063).

  <a id="reading-method-capi_2b867f43a4314063"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33262)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33262):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  **Реализация C:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-254)

  Источник: [html_text_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-247) · [html_text_area_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-33253)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1193afdccb8e0d41).

  <a id="reading-method-capi_1193afdccb8e0d41"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Метки, группы и вспомогательные свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `form` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `html_for`, `col` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document.dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L34252)

  **Форма вызова [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L34252):**

  ```lm2
  document.dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-323) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  Источник: [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-323) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34244)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e4bf9ae39c65aa6).

  <a id="reading-method-capi_6e4bf9ae39c65aa6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L28337)

  **Форма вызова [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L28337):**

  ```lm2
  document.dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-160) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  Источник: [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-160) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_758854657d378332).

  <a id="reading-method-capi_758854657d378332"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28387)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28387):**

  ```lm2
  document.dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=ru#line-155)

  Источник: [html_fieldset_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=ru#line-147) · [html_fieldset_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_fieldset_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:28378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28378)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2be6f0c4f588a55).

  <a id="reading-method-capi_f2be6f0c4f588a55"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29913)

  Получить элемент формы, содержащий этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29913):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-195)

  Источник: [html_isindex_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-188) · [html_isindex_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29904)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47daf23bcb4b4c70).

  <a id="reading-method-capi_47daf23bcb4b4c70"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29962)

  **Форма вызова [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29962):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:29955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29955)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8be4cbea49bd8977).

  <a id="reading-method-capi_8be4cbea49bd8977"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29950)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29950):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  <a id="worked-capi_b42e50bc2d8e7d76"></a>
  **Пример на LMX · `dom_html_label_element_get_form`**

  Вызовем `dom_html_label_element_get_form` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_label_element_get_form(ele form)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-152)

  Источник: [html_label_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-145) · [html_label_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:29941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29941)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b42e50bc2d8e7d76).

  <a id="reading-method-capi_b42e50bc2d8e7d76"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29973)

  **Форма вызова [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29973):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29966)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_21dc87df11428144).

  <a id="reading-method-capi_21dc87df11428144"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29925)

  **Форма вызова [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29925):**

  ```lm2
  document.dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:29918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29918)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_726bcc992c9cba30).

  <a id="reading-method-capi_726bcc992c9cba30"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29936)

  **Форма вызова [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29936):**

  ```lm2
  document.dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:29929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29929)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9665f8ece46a1e88).

  <a id="reading-method-capi_9665f8ece46a1e88"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30010)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30010):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-96)

  Источник: [html_legend_element.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-89) · [html_legend_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:30001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30001)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c64015770f9fc4ec).

  <a id="reading-method-capi_c64015770f9fc4ec"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30718)

  **Форма вызова [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30718):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-260)

  Источник: [html_object_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:30711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30711)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63617727dbe9cafd).

  <a id="reading-method-capi_63617727dbe9cafd"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
