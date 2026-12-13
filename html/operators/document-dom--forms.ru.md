# Формы и элементы ввода

Формы и элементы ввода — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26587) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-forms"></a>
## Формы и элементы ввода

Элементы формы хранят значение, состояние выбора и доступность. Input, select, textarea и button имеют собственные наборы свойств; get читает свойство, set изменяет его.

### Формы и их параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `col`, `len` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29484)

  **Форма вызова [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29484):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29477)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cf7f068a88a7bdf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29495)

  **Форма вызова [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29495):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:29488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_511731d00cf621d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29542)

  Получите элементы управления формой под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29542):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  **Реализация C:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-169)

  Источник: [html_form_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-162) · [html_form_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:29533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29533)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1687bde682a20db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29506)

  **Форма вызова [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29506):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:29499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29499)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb84e603a43c6775).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29556)

  Получить количество элементов управления формы под этим элементом формы.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29556):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  <a id="worked-capi_28592d1167b2e5cd"></a>
  **Пример на LMX · `dom_html_form_element_get_length`**

  Вызовем `dom_html_form_element_get_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_form_element_get_length(ele len)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-189)

  Источник: [html_form_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-182) · [html_form_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29547)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28592d1167b2e5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29517)

  **Форма вызова [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29517):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:29510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29510)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_de9e437feb9669e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29528)

  **Форма вызова [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29528):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:29521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29521)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_748cf4e2c7674602).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36720)

  Сбросить эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36720):**

  ```lm2
  document\dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  **Реализация C:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-281)

  Источник: [html_form_element.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-275) · [html_form_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:36713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36713)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4caa5f9232517cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29428)

  **Форма вызова [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29428):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  **Реализация через макрос:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-246) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29421)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c246d2a418376b82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29439)

  **Форма вызова [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29439):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  **Реализация через макрос:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-247) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:29432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29432)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_85ae3ed7f4bade9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29450)

  **Форма вызова [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29450):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  **Реализация через макрос:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-248) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7cbdae01e628c791).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29461)

  **Форма вызова [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29461):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  **Реализация через макрос:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-249) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29454)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_149d134424d6c3e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29472)

  **Форма вызова [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29472):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-250) · [тело макроса: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-211)

  Источник: [html_form_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:29465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29465)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9abb2c28aa279855).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36727)

  Отправьте эту форму

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36727):**

  ```lm2
  document\dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  **Реализация C:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-259)

  Источник: [html_form_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=ru#line-253) · [html_form_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:36713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36713)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c78042ced323cd5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Input и button

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `button`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `form`, `type`, `default_value` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28946)

  **Форма вызова [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28946):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:28939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28939)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60208146b16e27cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28922)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28922):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  **Реализация C:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-99)

  Источник: [html_button_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-92) · [html_button_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28913)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4dae1c164648a04e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28934)

  **Форма вызова [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28934):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  **Реализация C:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-243)

  Источник: [html_button_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:28927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_539bd056c605830e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28957)

  **Форма вызова [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28957):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:28950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11e5d54dbb4f8cb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28908)

  **Форма вызова [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28908):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  **Реализация C:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-229)

  Источник: [html_button_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28901)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08c336c79b821f00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28968)

  **Форма вызова [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28968):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  **Реализация через макрос:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-226) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:28961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28961)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f20f751dc5fc6f32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28979)

  **Форма вызова [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28979):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-187)

  Источник: [html_button_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28972)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4949959d8f9c6872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28874)

  **Форма вызова [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28874):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  **Реализация через макрос:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-224) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:28867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28867)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b16a01033af5df4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28862)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28862):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  **Реализация C:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-113)

  Источник: [html_button_element.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-106) · [html_button_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:28853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28853)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e5d19e4905587996).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28885)

  **Форма вызова [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28885):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  **Реализация через макрос:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-225) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28878)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5ea35bc137f167ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28991)

  **Форма вызова [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28991):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  **Реализация C:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-236)

  Источник: [html_button_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:28984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28984)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5459ca240bfbbb7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28896)

  **Форма вызова [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28896):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  **Реализация через макрос:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-227) · [тело макроса: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=ru#line-204)

  Источник: [html_button_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:28889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28889)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8d57456a6152ba3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36739)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36739):**

  ```lm2
  document\dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  **Реализация C:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-469)

  Источник: [html_input_element.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-463) · [html_input_element.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55465c380e16d950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:122 (libdom: dom_html_input_element_blur)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36746)

  Нажмите на этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36746):**

  ```lm2
  document\dom\libdom\dom_html_input_element_click(input_ele)
  ```

  **Реализация C:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-529)

  Источник: [html_input_element.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-523) · [html_input_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5814ba39534c6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:125 (libdom: dom_html_input_element_click)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36753)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36753):**

  ```lm2
  document\dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  **Реализация C:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-489)

  Источник: [html_input_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-483) · [html_input_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6786063f49a1ee52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:123 (libdom: dom_html_input_element_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30712)

  **Форма вызова [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30712):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:30705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30705)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7ca57ad5a28fb272).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:35 (libdom: dom_html_input_element_get_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:30705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30705)

- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30723)

  **Форма вызова [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30723):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:30716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30716)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7153e33a136344b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:41 (libdom: dom_html_input_element_get_access_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:30716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30716)

- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30734)

  **Форма вызова [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30734):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:30727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30727)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_390a8211bc3367d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:47 (libdom: dom_html_input_element_get_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:30727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30727)

- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30745)

  **Форма вызова [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30745):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:30738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30738)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_18f02fae6dd59242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:53 (libdom: dom_html_input_element_get_alt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:30738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30738)

- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30649)

  Получить проверенное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30649):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  **Реализация C:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-166)

  Источник: [html_input_element.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-159) · [html_input_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30640)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_382893322c54de57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:59 (libdom: dom_html_input_element_get_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30640)

- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30662)

  Получите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30662):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  **Реализация C:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-239)

  Источник: [html_input_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-232) · [html_input_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30653)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d67032cc2a46a01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:26 (libdom: dom_html_input_element_get_default_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30653)

- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30758)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30758):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  **Реализация C:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-199)

  Источник: [html_input_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-192) · [html_input_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30749)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fda0491e39f2897).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:20 (libdom: dom_html_input_element_get_default_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30749)

- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30675)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30675):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  **Реализация C:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-110)

  Источник: [html_input_element.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-103) · [html_input_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:30666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30666)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2cd56a0038463e07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:65 (libdom: dom_html_input_element_get_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:30666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30666)

- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30700)

  **Форма вызова [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30700):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  **Реализация C:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-444)

  Источник: [html_input_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:30693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30693)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0d3f24070fdf8bbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:32 (libdom: dom_html_input_element_get_form)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:30693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30693)

- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30624)

  **Форма вызова [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30624):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  **Реализация C:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-430)

  Источник: [html_input_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:30617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30617)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b8b4940db58b1269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:71 (libdom: dom_html_input_element_get_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:30617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30617)

- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30769)

  **Форма вызова [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30769):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30762)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9c637c65ca4e62b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:77 (libdom: dom_html_input_element_get_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30762)

- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30688)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30688):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  **Реализация C:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-138)

  Источник: [html_input_element.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-131) · [html_input_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:30679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30679)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ede9d40d39a46322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:83 (libdom: dom_html_input_element_get_read_only)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:30679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30679)

- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30612)

  **Форма вызова [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30612):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  **Реализация C:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-403)

  Источник: [html_input_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:30605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30605)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebd2ef10d7ef2f3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:89 (libdom: dom_html_input_element_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:30605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30605)

- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30780)

  **Форма вызова [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30780):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30773)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6c7d45c526673c73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:95 (libdom: dom_html_input_element_get_src)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30773)

- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30635)

  **Форма вызова [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30635):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  **Реализация C:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-416)

  Источник: [html_input_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30628)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_722e2265af08847f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:101 (libdom: dom_html_input_element_get_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30628)

- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30791)

  **Форма вызова [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30791):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  **Реализация через макрос:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-399) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:30784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30784)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8455057e974dcab1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:107 (libdom: dom_html_input_element_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:30784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30784)

- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30802)

  **Форма вызова [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30802):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30795)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_401414b6842cf83e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:110 (libdom: dom_html_input_element_get_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30795)

- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30813)

  **Форма вызова [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30813):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-356)

  Источник: [html_input_element.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30806)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ef69e3801d2bf568).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:116 (libdom: dom_html_input_element_get_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30806)

- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36760)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36760):**

  ```lm2
  document\dom\libdom\dom_html_input_element_select(input_ele)
  ```

  **Реализация C:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-509)

  Источник: [html_input_element.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-503) · [html_input_element.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0cdcd96195f1c242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:124 (libdom: dom_html_input_element_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36732)

- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30510)

  **Форма вызова [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30510):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  **Реализация через макрос:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-393) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:30503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30503)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_676c5496b7514b67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:38 (libdom: dom_html_input_element_set_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:30503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30503)

- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30521)

  **Форма вызова [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30521):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  **Реализация через макрос:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-394) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:30514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30514)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_36d7faa55b8e6f22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:44 (libdom: dom_html_input_element_set_access_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:30514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30514)

- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30532)

  **Форма вызова [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30532):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  **Реализация через макрос:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-395) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30525)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_482d13d40748a60b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:50 (libdom: dom_html_input_element_set_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30525)

- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30543)

  **Форма вызова [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30543):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  **Реализация через макрос:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-396) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:30536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30536)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d966aa62c648f77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:56 (libdom: dom_html_input_element_set_alt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:30536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30536)

- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30459)

  Установить проверенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30459):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  **Реализация C:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-185)

  Источник: [html_input_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-178) · [html_input_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30450)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2425e0d08692d18a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:62 (libdom: dom_html_input_element_set_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30450)

- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30472)

  Установите свойство defaultChecked.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30472):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  **Реализация C:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-254)

  Источник: [html_input_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-247) · [html_input_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:30463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30463)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2ec129e88aa6052e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:29 (libdom: dom_html_input_element_set_default_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:30463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30463)

- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30556)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30556):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  **Реализация C:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-217)

  Источник: [html_input_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-210) · [html_input_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:30547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30547)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8f4bc41b617746d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:23 (libdom: dom_html_input_element_set_default_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:30547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30547)

- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30485)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30485):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  **Реализация C:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-124)

  Источник: [html_input_element.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-117) · [html_input_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:30476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30476)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_931ef66083aee89a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:68 (libdom: dom_html_input_element_set_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:30476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30476)

- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30825)

  **Форма вызова [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30825):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  **Реализация C:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-437)

  Источник: [html_input_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30818)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4758bbbf1a5d2fb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:74 (libdom: dom_html_input_element_set_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30818)

- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30567)

  **Форма вызова [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30567):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  **Реализация через макрос:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-397) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:30560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30560)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b902b24ebb479cfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:80 (libdom: dom_html_input_element_set_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:30560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30560)

- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30498)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30498):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  **Реализация C:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-152)

  Источник: [html_input_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-145) · [html_input_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:30489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30489)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_33674863fbfd973e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:86 (libdom: dom_html_input_element_set_read_only)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:30489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30489)

- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30445)

  **Форма вызова [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30445):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  <a id="worked-capi_d638dec61d6b0114"></a>
  **Пример на LMX · `dom_html_input_element_set_size`**

  Вызовем `dom_html_input_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_input_element_set_size(input size)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-410)

  Источник: [html_input_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30438)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d638dec61d6b0114).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:92 (libdom: dom_html_input_element_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30438)

- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30578)

  **Форма вызова [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30578):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  **Реализация через макрос:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-398) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:30571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30571)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8b69e9358d3491e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:98 (libdom: dom_html_input_element_set_src)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:30571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30571)

- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30836)

  **Форма вызова [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30836):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  **Реализация C:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-423)

  Источник: [html_input_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30829)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_801c60260a23a4a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:104 (libdom: dom_html_input_element_set_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30829)

- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30589)

  **Форма вызова [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30589):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  **Реализация через макрос:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-400) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:30582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30582)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b16655879bbcc0ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:113 (libdom: dom_html_input_element_set_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:30582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30582)

- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30600)

  **Форма вызова [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30600):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  **Реализация через макрос:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-401) · [тело макроса: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=ru#line-373)

  Источник: [html_input_element.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:30593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30593)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3eeed90a8ad2a9a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_input_element.h:119 (libdom: dom_html_input_element_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:30593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30593)

### Выбор из списка

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name`, `text` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `value`, `form`, `name`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32854)

  function

  **Форма вызова [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32854):**

  ```lm2
  document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  **Реализация C:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-637)

  Источник: [html_select_element.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-636) · [html_select_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32843)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0dbb77b8862760f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32838)

  Коллекция элементов OPTION этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32838):**

  ```lm2
  document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  **Реализация C:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-483)

  Источник: [html_select_element.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-476) · [html_select_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32829)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_30e61df7138c4ddc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Форма вызова `dom_html_opt_group_element_get_form`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [html_opt_group_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=ru#line-18) · [Описание LMX: netsurf_extra_libdom.lmx:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libdom.lmx&lang=ru#line-927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ddccbd493f1616c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L32080)

  Получите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L32080):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  **Реализация C:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-130)

  Источник: [html_option_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-123) · [html_option_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:32071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32071)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6064da74e61ddc54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32093)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32093):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  **Реализация C:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-281)

  Источник: [html_option_element.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-274) · [html_option_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:32084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32084)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_953bb1c777e43382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32119)

  Публичные API

  **Форма вызова [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32119):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  **Реализация C:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-95)

  Источник: [html_option_element.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-93) · [html_option_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:32111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28613e4d7584f674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L32066)

  Получите index этой опции в ее родительском элементе.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L32066):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  **Реализация C:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-255)

  Источник: [html_option_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-248) · [html_option_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:32057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32057)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5a177184d7d8e78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32133)

  Получить свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32133):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  **Реализация C:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-309)

  Источник: [html_option_element.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-302) · [html_option_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:32124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32124)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f37746753c57f07e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32106)

  Получить выбранную недвижимость

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32106):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  **Реализация C:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-345)

  Источник: [html_option_element.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-338) · [html_option_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:32097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32097)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e42eb4232eee980).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32146)

  Получить текст, содержащийся в опции

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32146):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  **Реализация C:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-241)

  Источник: [html_option_element.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-234) · [html_option_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:32137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32137)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fc27b625ad228843).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32159)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32159):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  **Реализация C:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-373)

  Источник: [html_option_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-366) · [html_option_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:32150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32150)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebb5b5fc905c9d34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31999)

  Установите свойство defaultSelected.

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31999):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  **Реализация C:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-145)

  Источник: [html_option_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-138) · [html_option_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31990)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_df040ba60c044e13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32012)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32012):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  **Реализация C:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-295)

  Источник: [html_option_element.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-288) · [html_option_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:32003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd1ee1bc775e5e4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32039)

  Установите свойство метки

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32039):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  **Реализация C:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-327)

  Источник: [html_option_element.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-320) · [html_option_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:32030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32030)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a4eee432c9262df7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L32025)

  Установить выбранное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L32025):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  **Реализация C:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-359)

  Источник: [html_option_element.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-352) · [html_option_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:32016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32016)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19b85361600d53a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32052)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32052):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  **Реализация C:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-402)

  Источник: [html_option_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=ru#line-395) · [html_option_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:32043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32043)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3e97334399bfadd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32189)

  Получите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32189):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  **Реализация C:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-97)

  Источник: [html_options_collection.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-90) · [html_options_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:32180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9cd26c0e24f905c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32219)

  Получить узел с определенным index

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32219):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  **Реализация C:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-128)

  Источник: [html_options_collection.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-120) · [html_options_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:32208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32208)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_efc58562932d9a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32175)

  Получить узел в коллекции по имени

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32175):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  **Реализация C:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-142)

  Источник: [html_options_collection.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-134) · [html_options_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:32164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_01728e8500111ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36770)

  Запросить ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36770):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  col object коллекции

  </details>

  **Реализация C:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-219)

  Источник: [html_options_collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-214) · [html_options_collection.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:36765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36765)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d182eee94abb5bfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32203)

  Установите длину этого dom_html_options_collection

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32203):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  **Реализация C:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-110)

  Источник: [html_options_collection.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-103) · [html_options_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32194)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2f4baafd8a6c2be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36776)

  Выпустите ссылку на эту коллекцию

  **Форма вызова [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36776):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  col object коллекции

  </details>

  **Реализация C:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-232)

  Источник: [html_options_collection.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=ru#line-227) · [html_options_collection.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:36765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36765)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c8e692e399103c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36970)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36970):**

  ```lm2
  document\dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  **Реализация C:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-693)

  Источник: [html_select_element.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-687) · [html_select_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:36963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36963)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ae2fef6cdc3bf79b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36977)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36977):**

  ```lm2
  document\dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  **Реализация C:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-713)

  Источник: [html_select_element.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-707) · [html_select_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:36963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36963)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bff1061d97c5f181).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32757)

  Отключен ли этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32757):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-497)

  Источник: [html_select_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-490) · [html_select_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:32748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32748)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f6e2d958cf0e1ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32784)

  Получить форму, связанную с выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32784):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-465)

  Источник: [html_select_element.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-458) · [html_select_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:32775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32775)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2700b8990220d450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32868)

  Получить количество опций в этом элементе выбора

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32868):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  **Реализация C:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-423)

  Источник: [html_select_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-416) · [html_select_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:32859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32859)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7dab384888552642).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32770)

  Может ли этот элемент быть выбран несколько раз

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32770):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  **Реализация C:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-525)

  Источник: [html_select_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-518) · [html_select_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:32761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32761)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8a40ba97213a57e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32798)

  Получить свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32798):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  **Реализация C:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-553)

  Источник: [html_select_element.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-546) · [html_select_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:32789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32789)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_dbd2c5732153f61c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32717)

  Получить порядковый index выбранного варианта

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32717):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-206)

  Источник: [html_select_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-199) · [html_select_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:32708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32708)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2db8606d1ad09627).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32730)

  Получить свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32730):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  **Реализация C:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-586)

  Источник: [html_select_element.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-579) · [html_select_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:32721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32721)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2f7aac0e6793d12e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32743)

  Получить свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32743):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  **Реализация C:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-614)

  Источник: [html_select_element.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-607) · [html_select_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:32734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32734)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c3174129deb0c8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32811)

  Получить type управления выбором

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32811):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  **Реализация C:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-180)

  Источник: [html_select_element.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-173) · [html_select_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:32802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32802)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4f5fb370fb547a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32824)

  Получить значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32824):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  **Реализация C:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-303)

  Источник: [html_select_element.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-296) · [html_select_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:32815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32815)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7b009e187169dd64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32615)

  **Форма вызова [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32615):**

  ```lm2
  document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-650)

  Источник: [html_select_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:32608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32608)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1c90ccabe7672af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32663)

  Установить отключенный статус этого элемента

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32663):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-511)

  Источник: [html_select_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-504) · [html_select_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:32654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32654)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_313f2d68462bba87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32882)

  Установите количество опций в этом элементе выбора

  **Результат:** DOM_NOT_SUPPORTED_ERR.

  todo: как быть с установкой длины object дочерних опций?

  **Форма вызова [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32882):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  **Реализация C:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-449)

  Источник: [html_select_element.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-440) · [html_select_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:32873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32873)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9459654aa2d4df38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32676)

  Установите, может ли этот элемент быть выбран несколько раз.

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32676):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  **Реализация C:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-539)

  Источник: [html_select_element.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-532) · [html_select_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:32667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aca48347373e92de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32690)

  Установите свойство имени

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32690):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  **Реализация C:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-569)

  Источник: [html_select_element.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-562) · [html_select_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:32681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32681)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_013cd27fd0d87091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32623)

  Установить порядковый index выбранной опции

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32623):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  **Реализация C:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-264)

  Источник: [html_select_element.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-257) · [html_select_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:32608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32608)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_687b7f7b915f167a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32636)

  Установите свойство размера

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32636):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  <a id="worked-capi_3d4d14ddae1d214d"></a>
  **Пример на LMX · `dom_html_select_element_set_size`**

  Вызовем `dom_html_select_element_set_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_select_element_set_size(ele size)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-600)

  Источник: [html_select_element.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-593) · [html_select_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:32627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32627)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d4d14ddae1d214d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32649)

  Установите свойство tabindex

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32649):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  **Реализация C:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-628)

  Источник: [html_select_element.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-621) · [html_select_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:32640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32640)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50893561f482bab5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32703)

  Установите значение этого элемента управления формой

  **Результат:** DOM_NO_ERR в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32703):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  **Реализация C:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-363)

  Источник: [html_select_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=ru#line-356) · [html_select_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:32694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32694)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63bb3f731f5c16d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Многострочный текст

| Аргументы | Назначение и использование |
| --- | --- |
| `text_area`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `default_value`, `form`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36814)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36814):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-470)

  Источник: [html_text_area_element.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-464) · [html_text_area_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36807)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5834803e39f58b3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36821)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36821):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-490)

  Источник: [html_text_area_element.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-484) · [html_text_area_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36807)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_58fa931c5f79750b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34309)

  **Форма вызова [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34309):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:34302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34302)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a4c98494b4f54d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34236)

  **Форма вызова [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34236):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  **Реализация C:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-417)

  Источник: [html_text_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34229)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5b12ee2bdf69728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34322)

  Получите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34322):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  **Реализация C:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-171)

  Источник: [html_text_area_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-164) · [html_text_area_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:34313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34313)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e6ccc14cba74d18b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34272)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34272):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  **Реализация C:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-115)

  Источник: [html_text_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-108) · [html_text_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:34263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34263)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_849548b24122d699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34297)

  **Форма вызова [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34297):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  **Реализация C:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-445)

  Источник: [html_text_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:34290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34290)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e0f4f75a52870ea2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34333)

  **Форма вызова [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34333):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-351)

  Источник: [html_text_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:34326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34326)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2aadcf3288c98bc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34285)

  Получите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34285):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  **Реализация C:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-143)

  Источник: [html_text_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-136) · [html_text_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:34276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34276)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1dffd820ec8353b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34247)

  **Форма вызова [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34247):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  <a id="worked-capi_f87ca8e1ec325103"></a>
  **Пример на LMX · `dom_html_text_area_element_get_rows`**

  Вызовем `dom_html_text_area_element_get_rows` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_text_area_element_get_rows(text_area rows)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-431)

  Источник: [html_text_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:34240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34240)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f87ca8e1ec325103).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34258)

  **Форма вызова [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34258):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  **Реализация C:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-403)

  Источник: [html_text_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:34251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34251)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9a15595e2059bbaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34344)

  **Форма вызова [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34344):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  **Реализация C:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-391)

  Источник: [html_text_area_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:34337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34337)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff68915e4fa87800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34357)

  Получить свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34357):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  **Реализация C:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-221)

  Источник: [html_text_area_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-214) · [html_text_area_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:34348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34348)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_08a066ac532aea5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36828)

  Выберите этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36828):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  **Реализация C:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-510)

  Источник: [html_text_area_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-504) · [html_text_area_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36807)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d1ba941f6b32a98c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34187)

  **Форма вызова [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34187):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  **Реализация через макрос:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-388) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3ced66a9ef5ea515).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34369)

  **Форма вызова [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34369):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  **Реализация C:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-424)

  Источник: [html_text_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:34362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34362)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2671760ae9a61793).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34200)

  Установите свойство defaultValue.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34200):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  **Реализация C:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-199)

  Источник: [html_text_area_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-192) · [html_text_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:34191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ebf24f00a2147ff0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34162)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34162):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  **Реализация C:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-129)

  Источник: [html_text_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-122) · [html_text_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:34153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34153)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_db061440ab21df20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34211)

  **Форма вызова [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34211):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  **Реализация через макрос:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-389) · [тело макроса: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-368)

  Источник: [html_text_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:34204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34204)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f5fd45fda6412908).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34175)

  Установите свойство readOnly.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34175):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  **Реализация C:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-157)

  Источник: [html_text_area_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-150) · [html_text_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:34166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34166)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9063d959d5bb97d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34380)

  **Форма вызова [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34380):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  **Реализация C:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-438)

  Источник: [html_text_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:34373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34373)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49fdcdefee9fc2d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34391)

  **Форма вызова [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34391):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  **Реализация C:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-410)

  Источник: [html_text_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:34384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34384)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2b867f43a4314063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34224)

  Установите свойство значения

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34224):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  **Реализация C:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-254)

  Источник: [html_text_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=ru#line-247) · [html_text_area_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:34215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-34215)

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

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35226)

  **Форма вызова [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35226):**

  ```lm2
  document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  **Реализация в заголовке:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35218)

  Источник: [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35218) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35218)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6e4bf9ae39c65aa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29298)

  **Форма вызова [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29298):**

  ```lm2
  document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  Источник: [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_758854657d378332).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29348)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29348):**

  ```lm2
  document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=ru#line-155)

  Источник: [html_fieldset_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=ru#line-147) · [html_fieldset_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_fieldset_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:29339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29339)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f2be6f0c4f588a55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30874)

  Получить элемент формы, содержащий этот элемент

  **Результат:** DOM_NO_ERR об успехе.

  **Форма вызова [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30874):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-195)

  Источник: [html_isindex_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=ru#line-188) · [html_isindex_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:30865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30865)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47daf23bcb4b4c70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30923)

  **Форма вызова [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30923):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:30916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30916)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8be4cbea49bd8977).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30911)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30911):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  <a id="worked-capi_b42e50bc2d8e7d76"></a>
  **Пример на LMX · `dom_html_label_element_get_form`**

  Вызовем `dom_html_label_element_get_form` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_label_element_get_form(ele form)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-152)

  Источник: [html_label_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-145) · [html_label_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:30902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30902)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b42e50bc2d8e7d76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30934)

  **Форма вызова [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30934):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-181)

  Источник: [html_label_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_21dc87df11428144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30886)

  **Форма вызова [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30886):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  **Реализация через макрос:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-217) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:30879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30879)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_726bcc992c9cba30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30897)

  **Форма вызова [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30897):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  **Реализация через макрос:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-218) · [тело макроса: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=ru#line-198)

  Источник: [html_label_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:30890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30890)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9665f8ece46a1e88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30971)

  Получите object dom_html_form_element.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30971):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-96)

  Источник: [html_legend_element.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=ru#line-89) · [html_legend_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30962)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c64015770f9fc4ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31679)

  **Форма вызова [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31679):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  **Реализация C:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-260)

  Источник: [html_object_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:31672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31672)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_63617727dbe9cafd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:21 (libdom: dom_html_object_element_get_form)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:31672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31672)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
