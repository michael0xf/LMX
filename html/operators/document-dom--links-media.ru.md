# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26587) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-links-media"></a>
## Ссылки, изображения и встроенные объекты

HTML-ссылки и встроенные объекты имеют специализированные свойства: адреса, размеры и параметры размещения. Эти методы меняют DOM-представление элемента; загрузка ресурса выполняется окружающим приложением.

### Ссылки и области перехода

| Аргументы | Назначение и использование |
| --- | --- |
| `anchor`, `ele`, `area` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `href`, `target`, `rel`, `rev`, `hreflang`, `type`, `charset`, `name` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `coords`, `shape` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `tab_index`, `access_key`, `alt`, `disabled`, `no_href` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36670)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36670):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  <a id="worked-capi_899d4ab586609ca0"></a>
  **Пример на LMX · `dom_html_anchor_element_blur`**

  Вызовем `dom_html_anchor_element_blur` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_anchor_element_blur(ele)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-221)

  Источник: [html_anchor_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-215) · [html_anchor_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:36663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36663)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_899d4ab586609ca0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36677)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36677):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  **Реализация C:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-241)

  Источник: [html_anchor_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-235) · [html_anchor_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:36663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-36663)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_747f18fe5a8e37c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28010)

  **Форма вызова [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28010):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:28003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28003)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c45c5ffdbfbd5c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L28021)

  **Форма вызова [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L28021):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:28014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28014)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4f1462c341834bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28032)

  **Форма вызова [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28032):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:28025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28025)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_355d77c67ba554e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28043)

  **Форма вызова [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28043):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:28036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28036)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5459aca86bea2ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28054)

  **Форма вызова [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28054):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:28047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28047)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8fb38519187c830).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28065)

  **Форма вызова [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28065):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:28058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28058)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f9d651d32e5c2ff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L28076)

  **Форма вызова [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L28076):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:28069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28069)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1a2c6b1c8d41201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L28087)

  **Форма вызова [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L28087):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:28080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28080)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa9f4a74b0488dd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28098)

  **Форма вызова [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28098):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:28091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28091)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b89147f3a5392be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27998)

  **Форма вызова [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27998):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  **Реализация C:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-200)

  Источник: [html_anchor_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:27991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27991)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0eb7a4ce7d8640eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28109)

  **Форма вызова [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28109):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:28102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28102)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd0115015592ee57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28120)

  **Форма вызова [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28120):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28113)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b2bc7b3ae7efa669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27876)

  **Форма вызова [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27876):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:27869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27869)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_277659759e5e58ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27887)

  **Форма вызова [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27887):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:27880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27880)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12a9a37f24897d22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27898)

  **Форма вызова [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27898):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:27891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27891)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_459926aefd8fd8f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27909)

  **Форма вызова [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27909):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:27902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27902)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a541bb40c3b0806a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27920)

  **Форма вызова [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27920):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:27913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27913)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1686f7517785dcae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27931)

  **Форма вызова [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27931):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:27924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27924)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28b9cc11300b2b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27942)

  **Форма вызова [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27942):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:27935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27935)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb1031319d69cb53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27953)

  **Форма вызова [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27953):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:27946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27946)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_345bf7461453cf5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27964)

  **Форма вызова [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27964):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:27957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27957)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1957f6786cf5ce22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28132)

  **Форма вызова [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28132):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  **Реализация C:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-207)

  Источник: [html_anchor_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:28125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28125)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4ec0da3f1e2196a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27975)

  **Форма вызова [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27975):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27968)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c2440feae9c2cfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27986)

  **Форма вызова [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27986):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:27979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27979)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fec46ff5595e952e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28499)

  **Форма вызова [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28499):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28492)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_525c3b81f1460a7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28510)

  **Форма вызова [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28510):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:28503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28503)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e254de453bfd0fc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28521)

  **Форма вызова [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28521):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:28514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28514)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c3c2bd8055644647).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28532)

  **Форма вызова [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28532):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28525)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e90d15f423aed1a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28487)

  Получите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28487):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  **Реализация C:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-94)

  Источник: [html_area_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-87) · [html_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:28478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28478)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_68a6dc2cd760a53b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28543)

  **Форма вызова [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28543):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:28536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28536)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7fabd8da10472cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28473)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28473):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  **Реализация C:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-122)

  Источник: [html_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-115) · [html_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:28464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28464)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_769a1e7e35b3fcea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28554)

  **Форма вызова [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28554):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:28547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28547)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_145165345fde7088).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28404)

  **Форма вызова [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28404):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:28397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28397)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d8f79ee46a59a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28415)

  **Форма вызова [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28415):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:28408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28408)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_65cc76a2bd0be029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28426)

  **Форма вызова [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28426):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:28419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28419)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_10e8b9baecd7fbe0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28437)

  **Форма вызова [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28437):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:28430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28430)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e7b31164993952b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28392)

  Установите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28392):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  **Реализация C:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-108)

  Источник: [html_area_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-101) · [html_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:28383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28383)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_757fb3bdfb587d7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28448)

  **Форма вызова [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28448):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:28441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28441)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6f4603bf387b11d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28568)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28568):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  **Реализация C:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-136)

  Источник: [html_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-129) · [html_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:28559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28559)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9623214bc527cb72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28459)

  **Форма вызова [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28459):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28452)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e3504ee22a92d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31173)

  **Форма вызова [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31173):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:31166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31166)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ceb51e58f3a0c9b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31161)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31161):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-95)

  Источник: [html_link_element.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-88) · [html_link_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:31152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31152)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7da1ed8c9cd5c8e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31184)

  **Форма вызова [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31184):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:31177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a5d5be5f32e7f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31195)

  **Форма вызова [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31195):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:31188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31188)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52919d4f14701941).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31206)

  **Форма вызова [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31206):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:31199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31199)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aefe105bb496c3de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31217)

  **Форма вызова [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31217):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:31210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31210)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f480c82c7595279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31228)

  **Форма вызова [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31228):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:31221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31221)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_75dbc5adb35feaef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31239)

  **Форма вызова [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31239):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:31232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31232)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7125f17f4940eab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31250)

  **Форма вызова [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31250):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:31243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31243)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a1ce7a8f921027d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31070)

  **Форма вызова [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31070):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31063)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_abf16f58a7222a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31058)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31058):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-109)

  Источник: [html_link_element.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-102) · [html_link_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:31049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31049)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a255db1e79acb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L31081)

  **Форма вызова [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L31081):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31074)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a94e49a11de336).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31092)

  **Форма вызова [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31092):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:31085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31085)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_96ad213cb6e9453a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31103)

  **Форма вызова [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31103):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31096)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1cd2519116c12fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31114)

  **Форма вызова [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31114):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:31107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31107)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9eb0e54bab615c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31125)

  **Форма вызова [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31125):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:31118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31118)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a32e0766f7960cad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31136)

  **Форма вызова [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31136):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:31129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23b282b9bf008455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31147)

  **Форма вызова [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31147):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:31140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_244a6647ebe9ec62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Изображения и карты ссылок

| Аргументы | Назначение и использование |
| --- | --- |
| `image`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `src`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `alt`, `long_desc`, `areas` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30367)

  **Форма вызова [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30367):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:30360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30360)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e59ab68e8ad3d79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30378)

  **Форма вызова [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30378):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_270ae065e89b3a5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30389)

  **Форма вызова [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30389):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:30382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30382)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d67268888aa1406d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30308)

  **Форма вызова [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30308):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  **Реализация C:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-196)

  Источник: [html_image_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:30301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30301)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5dbd08a5802f8f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30319)

  **Форма вызова [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30319):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  **Реализация C:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-210)

  Источник: [html_image_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30312)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70628f97947afbf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30355)

  Получите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30355):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  **Реализация C:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-259)

  Источник: [html_image_element.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-252) · [html_image_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:30346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30346)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6bfc9964ffe6aa22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30400)

  **Форма вызова [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30400):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30393)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6a9bfbc1f91a6289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30411)

  **Форма вызова [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30411):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:30404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30404)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bcc6c8a1584e411).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30422)

  **Форма вызова [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30422):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:30415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fbd190f9ffd8440).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30433)

  **Форма вызова [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30433):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:30426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30426)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2356923ddb028de1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30330)

  **Форма вызова [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30330):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  **Реализация C:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-224)

  Источник: [html_image_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:30323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30323)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_657f2fa93ffc765c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30341)

  **Форма вызова [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30341):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  <a id="worked-capi_3b29c50e550657ae"></a>
  **Пример на LMX · `dom_html_image_element_get_width`**

  Вызовем `dom_html_image_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_image_element_get_width(image width)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-238)

  Источник: [html_image_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:30334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30334)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3b29c50e550657ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30230)

  **Форма вызова [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30230):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:30223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30223)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e829e32044e877d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30241)

  **Форма вызова [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30241):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:30234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_873a69dfdc8a3147).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30252)

  **Форма вызова [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30252):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:30245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30245)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c35775acd8e41df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30171)

  **Форма вызова [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30171):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  **Реализация C:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-203)

  Источник: [html_image_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:30164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6271f66bb712f65f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30182)

  **Форма вызова [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30182):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  **Реализация C:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-217)

  Источник: [html_image_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:30175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30175)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f17c7e3146e84d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30218)

  Установите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30218):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  **Реализация C:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-273)

  Источник: [html_image_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-266) · [html_image_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:30209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30209)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49c47008ed6c8ad9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30263)

  **Форма вызова [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30263):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:30256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30256)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_44fe7d51fb490555).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30274)

  **Форма вызова [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30274):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:30267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30267)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52d897eb37042889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30285)

  **Форма вызова [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30285):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:30278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30278)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c360c6e7ccb9466).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30296)

  **Форма вызова [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30296):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:30289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30289)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ba920c62b60384cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30193)

  **Форма вызова [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30193):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  **Реализация C:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-231)

  Источник: [html_image_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:30186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30186)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9fac7d69d80931e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30204)

  **Форма вызова [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30204):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  **Реализация C:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-245)

  Источник: [html_image_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:30197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30197)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf01553d280e449b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31276)

  Получить собственность на территории

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31276):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  **Реализация C:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-213)

  Источник: [html_map_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-205) · [html_map_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:31267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31267)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d0798b1968b3f98f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31288)

  **Форма вызова [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31288):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-153)

  Источник: [html_map_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:31281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31281)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6af88a98190ca9c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31262)

  **Форма вызова [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31262):**

  ```lm2
  document\dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-170)

  Источник: [html_map_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-22) · [Адаптер LMX: document.lm2:31255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31255)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cea96c66c5894016).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Фреймы

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `src`, `name` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `long_desc`, `no_resize`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29675)

  **Форма вызова [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29675):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  **Реализация C:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-223)

  Источник: [html_frame_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29667) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95730103e6e00902).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29698)

  **Форма вызова [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29698):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:29691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29691)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9531d9e1230ee56f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29687)

  **Форма вызова [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29687):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:29680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29680)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1450ffecbc2dadf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29709)

  **Форма вызова [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29709):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:29702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29702)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4b79445e6feb6b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29720)

  **Форма вызова [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29720):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:29713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29713)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b2558f25b1e4077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29731)

  **Форма вызова [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29731):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29724)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cab28fb174e148d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29662)

  Получите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29662):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  **Реализация C:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-94)

  Источник: [html_frame_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-87) · [html_frame_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:29653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29653)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24cebd5d3228323e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29742)

  **Форма вызова [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29742):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:29735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29735)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f78c74dc371f36d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29753)

  **Форма вызова [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29753):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:29746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29746)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7672d615ad4cd300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29593)

  **Форма вызова [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29593):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:29586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29586)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72886db98b1e9540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29582)

  **Форма вызова [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29582):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:29575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29575)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5050c28d6db130b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29604)

  **Форма вызова [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29604):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:29597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29597)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5deb98598541e078).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29615)

  **Форма вызова [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29615):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:29608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29608)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4d6d1af58a17167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29626)

  **Форма вызова [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29626):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:29619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29619)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0de56843edd022b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29570)

  Установите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29570):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  <a id="worked-capi_7125bfbb82eca3ff"></a>
  **Пример на LMX · `dom_html_frame_element_set_no_resize`**

  Вызовем `dom_html_frame_element_set_no_resize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_frame_element_set_no_resize(ele no_resize)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-108)

  Источник: [html_frame_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-101) · [html_frame_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:29561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29561)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7125bfbb82eca3ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29637)

  **Форма вызова [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29637):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:29630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29630)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9392a28ee25c092a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29648)

  **Форма вызова [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29648):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:29641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29641)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1c353ac0edb6c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29791)

  **Форма вызова [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29791):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:29783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29783)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60dbdcf2520fa3b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29803)

  **Форма вызова [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29803):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:29795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29795)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11dbe57f0d2cd84b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29766)

  **Форма вызова [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29766):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:29758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29758)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50adab5fbbfd110c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29778)

  **Форма вызова [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29778):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:29770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29770)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9545585bb9ffce9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Форма вызова [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:30064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50cee3c4d4c2950b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30048)

  Получите свойство content_document.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30048):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  **Реализация C:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-206)

  Источник: [html_iframe_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-199) · [html_iframe_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:30039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30039)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d2dc7bfb2ea65d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30082)

  **Форма вызова [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30082):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:30075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30075)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93d4605cb708bae3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30093)

  **Форма вызова [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30093):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:30086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30086)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1447aa2fc6f5762b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30060)

  **Форма вызова [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30060):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:30053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30053)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_810188a857e656bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30104)

  **Форма вызова [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30104):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:30097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30097)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bd33570d632c5bb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30115)

  **Форма вызова [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30115):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:30108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30108)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4ad5a8355bccb5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30126)

  **Форма вызова [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30126):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:30119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30119)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb5a418e38a6c4dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30137)

  **Форма вызова [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30137):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:30130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88e8cb1cd59e35c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30148)

  **Форма вызова [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30148):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_048b0649a5b819b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30159)

  **Форма вызова [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30159):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:30152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30152)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c05700b3c33bb5db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29946)

  **Форма вызова [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29946):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:29939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29939)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a6359f6226d10801).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29957)

  **Форма вызова [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29957):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:29950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29950)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1feda9872e30cb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29968)

  **Форма вызова [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29968):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:29961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29961)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28f2d2b90243a398).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29935)

  **Форма вызова [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29935):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29928)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fe3c955b486c20e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29979)

  **Форма вызова [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29979):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:29972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29972)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5b74775b0491fe4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29990)

  **Форма вызова [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29990):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:29983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29983)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64a5e0daeb352054).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30001)

  **Форма вызова [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30001):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:29994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29994)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_87781663236e25e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30012)

  **Форма вызова [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30012):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30005)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3c3201529f8a0d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30023)

  **Форма вызова [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30023):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:30016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30016)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70ef1e8a7c10e6b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30034)

  **Форма вызова [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30034):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:30027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30027)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_027d2b6b63600135).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

### Встроенные объекты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name`, `value`, `data` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `col`, `alt`, `tab_index`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28267)

  **Форма вызова [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28267):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:28260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28260)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e95fbe12f3290871).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28278)

  **Форма вызова [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28278):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:28271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28271)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4277c81cb894bd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28289)

  **Форма вызова [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28289):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:28282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28282)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc25afaabdd380c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28311)

  **Форма вызова [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28311):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:28304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28304)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_26ec02615962639b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28300)

  **Форма вызова [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28300):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:28293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28293)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a583943cfc63ab5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28322)

  **Форма вызова [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28322):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:28315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28315)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_48f040743750322d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28244)

  **Форма вызова [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28244):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  **Реализация C:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-198)

  Источник: [html_applet_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:28237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28237)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_585c9fdc5a49fa5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28333)

  **Форма вызова [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28333):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:28326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28326)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8614e609e670469f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28344)

  **Форма вызова [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28344):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:28337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28337)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0bb63b174e980f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28255)

  **Форма вызова [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28255):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  **Реализация C:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-212)

  Источник: [html_applet_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28248)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67cb26c0d6c2de64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28355)

  **Форма вызова [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28355):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  <a id="worked-capi_e1ad37c830d5739a"></a>
  **Пример на LMX · `dom_html_applet_element_get_width`**

  Вызовем `dom_html_applet_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_applet_element_get_width(applet width)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:28348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28348)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e1ad37c830d5739a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28144)

  **Форма вызова [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28144):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:28137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28137)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8e447bcad59c5c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28155)

  **Форма вызова [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28155):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:28148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28148)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e83b2d16d33e357a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28166)

  **Форма вызова [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28166):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:28159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_201b8602c517d595).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28188)

  **Форма вызова [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28188):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:28181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28181)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c87a0c604cf82a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28177)

  **Форма вызова [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28177):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:28170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28170)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a14110a672df7ca7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28199)

  **Форма вызова [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28199):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:28192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28192)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b1bbf46a58e38d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28367)

  **Форма вызова [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28367):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  **Реализация C:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-205)

  Источник: [html_applet_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e549f659607dadfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28210)

  **Форма вызова [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28210):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:28203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c302ac4cb9e1a77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28221)

  **Форма вызова [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28221):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:28214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28214)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d448f128c2005fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28378)

  **Форма вызова [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28378):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  **Реализация C:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-219)

  Источник: [html_applet_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:28371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28371)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7b45e36b30f1d71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28232)

  **Форма вызова [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28232):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:28225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28225)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_033e9387b1a93a81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29286)

  **Форма вызова [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29286):**

  ```lm2
  document\dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  Источник: [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d78ec3df0e4ddb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29292)

  **Форма вызова [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29292):**

  ```lm2
  document\dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  Источник: [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b86a4433545359bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29304)

  **Форма вызова [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29304):**

  ```lm2
  document\dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  Источник: [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29279)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d54578bfff6911d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31691)

  **Форма вызова [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31691):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:31684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31684)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2842094c11291b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:30 (libdom: dom_html_object_element_get_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-30) · [Адаптер LMX: document.lm2:31684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31684)

- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31702)

  **Форма вызова [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31702):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:31695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31695)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13be4bffc367081e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:36 (libdom: dom_html_object_element_get_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:31695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31695)

- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31713)

  **Форма вызова [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31713):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:31706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31706)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_398c693a057404de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:42 (libdom: dom_html_object_element_get_border)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:31706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31706)

- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31735)

  **Форма вызова [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31735):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31728)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55ede9614fdf5094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:24 (libdom: dom_html_object_element_get_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:31728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31728)

- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31724)

  **Форма вызова [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31724):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:31717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31717)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16950719823a6fa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:48 (libdom: dom_html_object_element_get_code_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:31717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31717)

- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31746)

  **Форма вызова [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31746):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:31739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31739)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17f4bd675617e476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:54 (libdom: dom_html_object_element_get_code_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:31739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31739)

- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31667)

  **Форма вызова [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31667):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  **Реализация C:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-286)

  Источник: [html_object_element.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:31659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31659) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:31659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31659)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2be378bc177468d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:126 (libdom: dom_html_object_element_get_content_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:31659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31659)

- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31757)

  **Форма вызова [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31757):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:31750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31750)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0407533a87107d31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:60 (libdom: dom_html_object_element_get_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:31750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31750)

- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31654)

  **Форма вызова [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31654):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  **Реализация C:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-246)

  Источник: [html_object_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5c8ddff79c1b447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:66 (libdom: dom_html_object_element_get_declare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31647)

- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31768)

  **Форма вызова [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31768):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:31761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31761)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a60761464e4e066).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:72 (libdom: dom_html_object_element_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:31761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31761)

- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31620)

  **Форма вызова [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31620):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  **Реализация C:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-204)

  Источник: [html_object_element.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:31613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31613)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cfe511fbca34bd21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:108 (libdom: dom_html_object_element_get_hspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:31613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31613)

- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31779)

  **Форма вызова [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31779):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:31772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31772)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f512721edaa8532e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:78 (libdom: dom_html_object_element_get_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:31772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31772)

- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31790)

  **Форма вызова [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31790):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:31783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31783)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c2c26b4e5336b81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:84 (libdom: dom_html_object_element_get_standby)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:31783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31783)

- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31631)

  **Форма вызова [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31631):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  **Реализация C:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-232)

  Источник: [html_object_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:31624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31624)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d49732ad2012a1c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:114 (libdom: dom_html_object_element_get_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:31624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31624)

- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31801)

  **Форма вызова [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31801):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:31794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31794)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_259e17b97aa8432f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:90 (libdom: dom_html_object_element_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:31794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31794)

- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31812)

  **Форма вызова [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31812):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:31805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31805)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd53723288836a62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:96 (libdom: dom_html_object_element_get_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:31805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31805)

- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31642)

  **Форма вызова [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31642):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  **Реализация C:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-218)

  Источник: [html_object_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:31635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31635)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_545d02f402d0fe8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:120 (libdom: dom_html_object_element_get_vspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:31635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31635)

- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31823)

  **Форма вызова [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31823):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:31816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31816)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_320991ecd1590978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:102 (libdom: dom_html_object_element_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:31816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31816)

- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31476)

  **Форма вызова [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31476):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_da5db566effda1d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:33 (libdom: dom_html_object_element_set_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31469)

- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31487)

  **Форма вызова [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31487):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:31480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31480)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4fb71d98ea3ce46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:39 (libdom: dom_html_object_element_set_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:31480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31480)

- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31498)

  **Форма вызова [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31498):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:31491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31491)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92469c796b6ff96d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:45 (libdom: dom_html_object_element_set_border)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:31491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31491)

- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31520)

  **Форма вызова [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31520):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:31513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31513)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7215c826d99e40b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:27 (libdom: dom_html_object_element_set_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:31513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31513)

- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31509)

  **Форма вызова [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31509):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:31502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31502)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47f2b12cf3e0f2c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:51 (libdom: dom_html_object_element_set_code_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:31502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31502)

- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31531)

  **Форма вызова [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31531):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:31524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8254ee7065b1c4ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:57 (libdom: dom_html_object_element_set_code_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:31524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31524)

- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31542)

  **Форма вызова [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31542):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:31535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31535)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e40494dda87b8690).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:63 (libdom: dom_html_object_element_set_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:31535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31535)

- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31464)

  **Форма вызова [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31464):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  **Реализация C:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-253)

  Источник: [html_object_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31457)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_977989ab3a244f45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:69 (libdom: dom_html_object_element_set_declare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31457)

- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31553)

  **Форма вызова [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31553):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:31546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31546)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d66c1efe398f7950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:75 (libdom: dom_html_object_element_set_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:31546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31546)

- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31835)

  **Форма вызова [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31835):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  **Реализация C:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-211)

  Источник: [html_object_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:31828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31828)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d43ed3cfdb9b044).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:111 (libdom: dom_html_object_element_set_hspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:31828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31828)

- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31564)

  **Форма вызова [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31564):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:31557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31557)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff4b325b906e02b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:81 (libdom: dom_html_object_element_set_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:31557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31557)

- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31575)

  **Форма вызова [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31575):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:31568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31568)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f72ad3ccabdab38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:87 (libdom: dom_html_object_element_set_standby)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:31568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31568)

- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31846)

  **Форма вызова [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31846):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  **Реализация C:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-239)

  Источник: [html_object_element.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:31839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31839)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46c8aed4972cfabc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:117 (libdom: dom_html_object_element_set_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:31839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31839)

- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31586)

  **Форма вызова [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31586):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:31579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31579)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_130cc9f7adec57be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:93 (libdom: dom_html_object_element_set_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:31579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31579)

- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31597)

  **Форма вызова [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31597):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:31590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31590)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6cdd4867e13fad46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:99 (libdom: dom_html_object_element_set_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:31590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31590)

- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31857)

  **Форма вызова [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31857):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  **Реализация C:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-225)

  Источник: [html_object_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:31850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31850)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e894325f432c4106).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:123 (libdom: dom_html_object_element_set_vspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:31850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31850)

- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31608)

  **Форма вызова [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31608):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:31601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31601)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_083c827596cc8a08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Исходник C: html_object_element.h:105 (libdom: dom_html_object_element_set_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:31601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31601)

- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32322)

  **Форма вызова [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32322):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-17) · [Адаптер LMX: document.lm2:32315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32315)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_686bb1682e00f2a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32333)

  **Форма вызова [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32333):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-23) · [Адаптер LMX: document.lm2:32326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32326)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5e9f4f3c793d490).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32300)

  **Форма вызова [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32300):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:32293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32293)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff15db6b376d8f6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32311)

  **Форма вызова [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32311):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:32304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32304)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7bd58ba8e5fd4af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32288)

  **Форма вызова [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32288):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-20) · [Адаптер LMX: document.lm2:32281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32281)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1fa0071ee2ee6958).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32255)

  **Форма вызова [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32255):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:32248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32248)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4a15f00f5a709c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32266)

  **Форма вызова [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32266):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:32259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32259)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d0c4450e4a2e349).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32277)

  **Форма вызова [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32277):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:32270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-32270)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_248a8758a30142cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
