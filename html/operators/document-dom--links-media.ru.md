# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.dom`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document.dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35674)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35674):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  <a id="worked-capi_899d4ab586609ca0"></a>
  **Пример на LMX · `dom_html_anchor_element_blur`**

  Вызовем `dom_html_anchor_element_blur` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_anchor_element_blur(ele)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-221)

  Источник: [html_anchor_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-215) · [html_anchor_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-91) · [LMX adapter: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_899d4ab586609ca0).

  <a id="reading-method-capi_899d4ab586609ca0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35681)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35681):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  **Реализация C:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-241)

  Источник: [html_anchor_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-235) · [html_anchor_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-92) · [LMX adapter: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-35667)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_747f18fe5a8e37c3).

  <a id="reading-method-capi_747f18fe5a8e37c3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27049)

  **Форма вызова [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27049):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:27042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27042)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c45c5ffdbfbd5c3).

  <a id="reading-method-capi_4c45c5ffdbfbd5c3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27060)

  **Форма вызова [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27060):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:27053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27053)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4f1462c341834bd).

  <a id="reading-method-capi_f4f1462c341834bd"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27071)

  **Форма вызова [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27071):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-31) · [LMX adapter: document.lm2:27064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27064)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_355d77c67ba554e9).

  <a id="reading-method-capi_355d77c67ba554e9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27082)

  **Форма вызова [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27082):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-37) · [LMX adapter: document.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27075)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5459aca86bea2ad).

  <a id="reading-method-capi_c5459aca86bea2ad"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27093)

  **Форма вызова [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27093):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-43) · [LMX adapter: document.lm2:27086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27086)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8fb38519187c830).

  <a id="reading-method-capi_e8fb38519187c830"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27104)

  **Форма вызова [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27104):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-49) · [LMX adapter: document.lm2:27097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27097)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f9d651d32e5c2ff3).

  <a id="reading-method-capi_f9d651d32e5c2ff3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27115)

  **Форма вызова [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27115):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-55) · [LMX adapter: document.lm2:27108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27108)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1a2c6b1c8d41201).

  <a id="reading-method-capi_b1a2c6b1c8d41201"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27126)

  **Форма вызова [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27126):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-61) · [LMX adapter: document.lm2:27119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27119)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa9f4a74b0488dd0).

  <a id="reading-method-capi_fa9f4a74b0488dd0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27137)

  **Форма вызова [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27137):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-67) · [LMX adapter: document.lm2:27130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b89147f3a5392be).

  <a id="reading-method-capi_4b89147f3a5392be"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27037)

  **Форма вызова [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27037):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  **Реализация C:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-200)

  Источник: [html_anchor_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-85) · [LMX adapter: document.lm2:27030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27030)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0eb7a4ce7d8640eb).

  <a id="reading-method-capi_0eb7a4ce7d8640eb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27148)

  **Форма вызова [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27148):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-73) · [LMX adapter: document.lm2:27141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd0115015592ee57).

  <a id="reading-method-capi_cd0115015592ee57"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27159)

  **Форма вызова [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27159):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-79) · [LMX adapter: document.lm2:27152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27152)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b2bc7b3ae7efa669).

  <a id="reading-method-capi_b2bc7b3ae7efa669"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L26915)

  **Форма вызова [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L26915):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:26908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26908)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_277659759e5e58ca).

  <a id="reading-method-capi_277659759e5e58ca"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L26926)

  **Форма вызова [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L26926):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-28) · [LMX adapter: document.lm2:26919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26919)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12a9a37f24897d22).

  <a id="reading-method-capi_12a9a37f24897d22"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L26937)

  **Форма вызова [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L26937):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-34) · [LMX adapter: document.lm2:26930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26930)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_459926aefd8fd8f8).

  <a id="reading-method-capi_459926aefd8fd8f8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L26948)

  **Форма вызова [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L26948):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-40) · [LMX adapter: document.lm2:26941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26941)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a541bb40c3b0806a).

  <a id="reading-method-capi_a541bb40c3b0806a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26959)

  **Форма вызова [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26959):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-46) · [LMX adapter: document.lm2:26952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1686f7517785dcae).

  <a id="reading-method-capi_1686f7517785dcae"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26970)

  **Форма вызова [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26970):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-52) · [LMX adapter: document.lm2:26963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26963)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28b9cc11300b2b2f).

  <a id="reading-method-capi_28b9cc11300b2b2f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L26981)

  **Форма вызова [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L26981):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-58) · [LMX adapter: document.lm2:26974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26974)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb1031319d69cb53).

  <a id="reading-method-capi_cb1031319d69cb53"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L26992)

  **Форма вызова [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L26992):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-64) · [LMX adapter: document.lm2:26985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26985)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_345bf7461453cf5d).

  <a id="reading-method-capi_345bf7461453cf5d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27003)

  **Форма вызова [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27003):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-70) · [LMX adapter: document.lm2:26996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26996)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1957f6786cf5ce22).

  <a id="reading-method-capi_1957f6786cf5ce22"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27171)

  **Форма вызова [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27171):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  **Реализация C:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-207)

  Источник: [html_anchor_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-88) · [LMX adapter: document.lm2:27164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27164)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4ec0da3f1e2196a2).

  <a id="reading-method-capi_4ec0da3f1e2196a2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27014)

  **Форма вызова [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27014):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-76) · [LMX adapter: document.lm2:27007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27007)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c2440feae9c2cfa).

  <a id="reading-method-capi_9c2440feae9c2cfa"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27025)

  **Форма вызова [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27025):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=ru#line-82) · [LMX adapter: document.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27018)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fec46ff5595e952e).

  <a id="reading-method-capi_fec46ff5595e952e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27538)

  **Форма вызова [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27538):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:27531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27531)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_525c3b81f1460a7a).

  <a id="reading-method-capi_525c3b81f1460a7a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27549)

  **Форма вызова [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27549):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:27542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27542)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e254de453bfd0fc4).

  <a id="reading-method-capi_e254de453bfd0fc4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27560)

  **Форма вызова [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27560):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:27553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c3c2bd8055644647).

  <a id="reading-method-capi_c3c2bd8055644647"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27571)

  **Форма вызова [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27571):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27564)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e90d15f423aed1a3).

  <a id="reading-method-capi_e90d15f423aed1a3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L27526)

  Получите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L27526):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  **Реализация C:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-94)

  Источник: [html_area_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-87) · [html_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27517)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_68a6dc2cd760a53b).

  <a id="reading-method-capi_68a6dc2cd760a53b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27582)

  **Форма вызова [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27582):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:27575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27575)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7fabd8da10472cc).

  <a id="reading-method-capi_f7fabd8da10472cc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27512)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27512):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  **Реализация C:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-122)

  Источник: [html_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-115) · [html_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:27503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27503)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_769a1e7e35b3fcea).

  <a id="reading-method-capi_769a1e7e35b3fcea"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27593)

  **Форма вызова [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27593):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:27586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27586)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_145165345fde7088).

  <a id="reading-method-capi_145165345fde7088"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27443)

  **Форма вызова [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27443):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:27436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27436)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d8f79ee46a59a07).

  <a id="reading-method-capi_4d8f79ee46a59a07"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27454)

  **Форма вызова [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27454):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27447)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_65cc76a2bd0be029).

  <a id="reading-method-capi_65cc76a2bd0be029"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27465)

  **Форма вызова [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27465):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:27458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27458)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_10e8b9baecd7fbe0).

  <a id="reading-method-capi_10e8b9baecd7fbe0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27476)

  **Форма вызова [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27476):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:27469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27469)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e7b31164993952b).

  <a id="reading-method-capi_8e7b31164993952b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L27431)

  Установите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L27431):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  **Реализация C:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-108)

  Источник: [html_area_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-101) · [html_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:27422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_757fb3bdfb587d7f).

  <a id="reading-method-capi_757fb3bdfb587d7f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27487)

  **Форма вызова [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27487):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:27480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27480)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6f4603bf387b11d).

  <a id="reading-method-capi_d6f4603bf387b11d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27607)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27607):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  **Реализация C:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-136)

  Источник: [html_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-129) · [html_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27598)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9623214bc527cb72).

  <a id="reading-method-capi_9623214bc527cb72"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27498)

  **Форма вызова [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27498):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:27491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27491)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e3504ee22a92d6).

  <a id="reading-method-capi_19e3504ee22a92d6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L30212)

  **Форма вызова [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L30212):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:30205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30205)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ceb51e58f3a0c9b8).

  <a id="reading-method-capi_ceb51e58f3a0c9b8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30200)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30200):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-95)

  Источник: [html_link_element.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-88) · [html_link_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:30191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7da1ed8c9cd5c8e6).

  <a id="reading-method-capi_7da1ed8c9cd5c8e6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L30223)

  **Форма вызова [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L30223):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:30216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30216)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a5d5be5f32e7f01).

  <a id="reading-method-capi_2a5d5be5f32e7f01"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30234)

  **Форма вызова [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30234):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:30227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30227)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52919d4f14701941).

  <a id="reading-method-capi_52919d4f14701941"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L30245)

  **Форма вызова [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L30245):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:30238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30238)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aefe105bb496c3de).

  <a id="reading-method-capi_aefe105bb496c3de"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L30256)

  **Форма вызова [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L30256):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:30249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30249)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f480c82c7595279).

  <a id="reading-method-capi_5f480c82c7595279"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L30267)

  **Форма вызова [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L30267):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:30260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30260)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_75dbc5adb35feaef).

  <a id="reading-method-capi_75dbc5adb35feaef"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L30278)

  **Форма вызова [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L30278):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-59) · [LMX adapter: document.lm2:30271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30271)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7125f17f4940eab).

  <a id="reading-method-capi_c7125f17f4940eab"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30289)

  **Форма вызова [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30289):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-65) · [LMX adapter: document.lm2:30282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30282)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a1ce7a8f921027d).

  <a id="reading-method-capi_4a1ce7a8f921027d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30109)

  **Форма вызова [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30109):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:30102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30102)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_abf16f58a7222a2f).

  <a id="reading-method-capi_abf16f58a7222a2f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30097)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30097):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  **Реализация C:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-109)

  Источник: [html_link_element.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-102) · [html_link_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:30088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30088)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a255db1e79acb2).

  <a id="reading-method-capi_38a255db1e79acb2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30120)

  **Форма вызова [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30120):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:30113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30113)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a94e49a11de336).

  <a id="reading-method-capi_38a94e49a11de336"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30131)

  **Форма вызова [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30131):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:30124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30124)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_96ad213cb6e9453a).

  <a id="reading-method-capi_96ad213cb6e9453a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L30142)

  **Форма вызова [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L30142):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:30135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30135)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1cd2519116c12fe).

  <a id="reading-method-capi_f1cd2519116c12fe"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L30153)

  **Форма вызова [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L30153):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:30146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30146)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9eb0e54bab615c21).

  <a id="reading-method-capi_9eb0e54bab615c21"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L30164)

  **Форма вызова [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L30164):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-56) · [LMX adapter: document.lm2:30157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30157)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a32e0766f7960cad).

  <a id="reading-method-capi_a32e0766f7960cad"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L30175)

  **Форма вызова [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L30175):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-62) · [LMX adapter: document.lm2:30168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30168)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23b282b9bf008455).

  <a id="reading-method-capi_23b282b9bf008455"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30186)

  **Форма вызова [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30186):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=ru#line-68) · [LMX adapter: document.lm2:30179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30179)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_244a6647ebe9ec62).

  <a id="reading-method-capi_244a6647ebe9ec62"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Изображения и карты ссылок

| Аргументы | Назначение и использование |
| --- | --- |
| `image`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `src`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `alt`, `long_desc`, `areas` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document.dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29406)

  **Форма вызова [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29406):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:29399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29399)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e59ab68e8ad3d79).

  <a id="reading-method-capi_4e59ab68e8ad3d79"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29417)

  **Форма вызова [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29417):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:29410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29410)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_270ae065e89b3a5f).

  <a id="reading-method-capi_270ae065e89b3a5f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L29428)

  **Форма вызова [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L29428):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29421)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d67268888aa1406d).

  <a id="reading-method-capi_d67268888aa1406d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29347)

  **Форма вызова [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29347):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  **Реализация C:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-196)

  Источник: [html_image_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-62) · [LMX adapter: document.lm2:29340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29340)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5dbd08a5802f8f0).

  <a id="reading-method-capi_c5dbd08a5802f8f0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L29358)

  **Форма вызова [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L29358):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  **Реализация C:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-210)

  Источник: [html_image_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-68) · [LMX adapter: document.lm2:29351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29351)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70628f97947afbf0).

  <a id="reading-method-capi_70628f97947afbf0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L29394)

  Получите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L29394):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  **Реализация C:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-259)

  Источник: [html_image_element.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-252) · [html_image_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-86) · [LMX adapter: document.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29385)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6bfc9964ffe6aa22).

  <a id="reading-method-capi_6bfc9964ffe6aa22"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29439)

  **Форма вызова [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29439):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-44) · [LMX adapter: document.lm2:29432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29432)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6a9bfbc1f91a6289).

  <a id="reading-method-capi_6a9bfbc1f91a6289"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29450)

  **Форма вызова [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29450):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bcc6c8a1584e411).

  <a id="reading-method-capi_1bcc6c8a1584e411"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29461)

  **Форма вызова [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29461):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-50) · [LMX adapter: document.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29454)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fbd190f9ffd8440).

  <a id="reading-method-capi_7fbd190f9ffd8440"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29472)

  **Форма вызова [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29472):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-56) · [LMX adapter: document.lm2:29465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29465)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2356923ddb028de1).

  <a id="reading-method-capi_2356923ddb028de1"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L29369)

  **Форма вызова [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L29369):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  **Реализация C:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-224)

  Источник: [html_image_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-74) · [LMX adapter: document.lm2:29362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29362)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_657f2fa93ffc765c).

  <a id="reading-method-capi_657f2fa93ffc765c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29380)

  **Форма вызова [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29380):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  <a id="worked-capi_3b29c50e550657ae"></a>
  **Пример на LMX · `dom_html_image_element_get_width`**

  Вызовем `dom_html_image_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_image_element_get_width(image width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-238)

  Источник: [html_image_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-80) · [LMX adapter: document.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29373)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3b29c50e550657ae).

  <a id="reading-method-capi_3b29c50e550657ae"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29269)

  **Форма вызова [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29269):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:29262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29262)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e829e32044e877d7).

  <a id="reading-method-capi_e829e32044e877d7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29280)

  **Форма вызова [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29280):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:29273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29273)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_873a69dfdc8a3147).

  <a id="reading-method-capi_873a69dfdc8a3147"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L29291)

  **Форма вызова [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L29291):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-41) · [LMX adapter: document.lm2:29284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29284)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c35775acd8e41df).

  <a id="reading-method-capi_4c35775acd8e41df"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29210)

  **Форма вызова [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29210):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  **Реализация C:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-203)

  Источник: [html_image_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-65) · [LMX adapter: document.lm2:29203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6271f66bb712f65f).

  <a id="reading-method-capi_6271f66bb712f65f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29221)

  **Форма вызова [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29221):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  **Реализация C:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-217)

  Источник: [html_image_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-71) · [LMX adapter: document.lm2:29214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29214)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f17c7e3146e84d0).

  <a id="reading-method-capi_5f17c7e3146e84d0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L29257)

  Установите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L29257):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  **Реализация C:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-273)

  Источник: [html_image_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-266) · [html_image_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-89) · [LMX adapter: document.lm2:29248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29248)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49c47008ed6c8ad9).

  <a id="reading-method-capi_49c47008ed6c8ad9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29302)

  **Форма вызова [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29302):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-47) · [LMX adapter: document.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29295)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_44fe7d51fb490555).

  <a id="reading-method-capi_44fe7d51fb490555"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29313)

  **Форма вызова [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29313):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52d897eb37042889).

  <a id="reading-method-capi_52d897eb37042889"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29324)

  **Форма вызова [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29324):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-53) · [LMX adapter: document.lm2:29317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29317)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c360c6e7ccb9466).

  <a id="reading-method-capi_0c360c6e7ccb9466"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29335)

  **Форма вызова [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29335):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-59) · [LMX adapter: document.lm2:29328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29328)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ba920c62b60384cb).

  <a id="reading-method-capi_ba920c62b60384cb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29232)

  **Форма вызова [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29232):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  **Реализация C:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-231)

  Источник: [html_image_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-77) · [LMX adapter: document.lm2:29225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29225)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9fac7d69d80931e).

  <a id="reading-method-capi_b9fac7d69d80931e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29243)

  **Форма вызова [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29243):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  **Реализация C:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-245)

  Источник: [html_image_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=ru#line-83) · [LMX adapter: document.lm2:29236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29236)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf01553d280e449b).

  <a id="reading-method-capi_bf01553d280e449b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L30315)

  Получить собственность на территории

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L30315):**

  ```lm2
  document.dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  **Реализация C:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-213)

  Источник: [html_map_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-205) · [html_map_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-25) · [LMX adapter: document.lm2:30306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d0798b1968b3f98f).

  <a id="reading-method-capi_d0798b1968b3f98f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30327)

  **Форма вызова [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30327):**

  ```lm2
  document.dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-153)

  Источник: [html_map_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-19) · [LMX adapter: document.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30320)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6af88a98190ca9c8).

  <a id="reading-method-capi_6af88a98190ca9c8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30301)

  **Форма вызова [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30301):**

  ```lm2
  document.dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-170)

  Источник: [html_map_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=ru#line-22) · [LMX adapter: document.lm2:30294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30294)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cea96c66c5894016).

  <a id="reading-method-capi_cea96c66c5894016"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Фреймы

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `src`, `name` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `long_desc`, `no_resize`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document.dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28714)

  **Форма вызова [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28714):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  **Реализация C:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-223)

  Источник: [html_frame_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:28706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28706) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:28706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28706)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95730103e6e00902).

  <a id="reading-method-capi_95730103e6e00902"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28737)

  **Форма вызова [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28737):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28730)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9531d9e1230ee56f).

  <a id="reading-method-capi_9531d9e1230ee56f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28726)

  **Форма вызова [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28726):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:28719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28719)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1450ffecbc2dadf2).

  <a id="reading-method-capi_1450ffecbc2dadf2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28748)

  **Форма вызова [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28748):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28741)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4b79445e6feb6b7).

  <a id="reading-method-capi_f4b79445e6feb6b7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28759)

  **Форма вызова [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28759):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:28752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28752)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b2558f25b1e4077).

  <a id="reading-method-capi_9b2558f25b1e4077"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28770)

  **Форма вызова [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28770):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:28763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28763)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cab28fb174e148d6).

  <a id="reading-method-capi_cab28fb174e148d6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28701)

  Получите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28701):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  **Реализация C:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-94)

  Источник: [html_frame_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-87) · [html_frame_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:28692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28692)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24cebd5d3228323e).

  <a id="reading-method-capi_24cebd5d3228323e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28781)

  **Форма вызова [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28781):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28774)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f78c74dc371f36d4).

  <a id="reading-method-capi_f78c74dc371f36d4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28792)

  **Форма вызова [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28792):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:28785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28785)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7672d615ad4cd300).

  <a id="reading-method-capi_7672d615ad4cd300"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28632)

  **Форма вызова [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28632):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28625)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72886db98b1e9540).

  <a id="reading-method-capi_72886db98b1e9540"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28621)

  **Форма вызова [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28621):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:28614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28614)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5050c28d6db130b).

  <a id="reading-method-capi_a5050c28d6db130b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28643)

  **Форма вызова [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28643):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:28636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28636)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5deb98598541e078).

  <a id="reading-method-capi_5deb98598541e078"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28654)

  **Форма вызова [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28654):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:28647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28647)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4d6d1af58a17167).

  <a id="reading-method-capi_b4d6d1af58a17167"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28665)

  **Форма вызова [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28665):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:28658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28658)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0de56843edd022b).

  <a id="reading-method-capi_b0de56843edd022b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28609)

  Установите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28609):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  <a id="worked-capi_7125bfbb82eca3ff"></a>
  **Пример на LMX · `dom_html_frame_element_set_no_resize`**

  Вызовем `dom_html_frame_element_set_no_resize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_frame_element_set_no_resize(ele no_resize)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-108)

  Источник: [html_frame_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-101) · [html_frame_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:28600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28600)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7125bfbb82eca3ff).

  <a id="reading-method-capi_7125bfbb82eca3ff"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28676)

  **Форма вызова [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28676):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:28669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28669)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9392a28ee25c092a).

  <a id="reading-method-capi_9392a28ee25c092a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28687)

  **Форма вызова [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28687):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28680)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1c353ac0edb6c9c).

  <a id="reading-method-capi_b1c353ac0edb6c9c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L28830)

  **Форма вызова [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L28830):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:28822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28822)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60dbdcf2520fa3b3).

  <a id="reading-method-capi_60dbdcf2520fa3b3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L28842)

  **Форма вызова [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L28842):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:28834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28834)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11dbe57f0d2cd84b).

  <a id="reading-method-capi_11dbe57f0d2cd84b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L28805)

  **Форма вызова [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L28805):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:28797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28797)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50adab5fbbfd110c).

  <a id="reading-method-capi_50adab5fbbfd110c"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L28817)

  **Форма вызова [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L28817):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:28809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28809)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9545585bb9ffce9a).

  <a id="reading-method-capi_9545585bb9ffce9a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29110)

  **Форма вызова [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29110):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29103)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50cee3c4d4c2950b).

  <a id="reading-method-capi_50cee3c4d4c2950b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29087)

  Получите свойство content_document.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29087):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  **Реализация C:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-206)

  Источник: [html_iframe_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-199) · [html_iframe_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-78) · [LMX adapter: document.lm2:29078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29078)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d2dc7bfb2ea65d).

  <a id="reading-method-capi_e9d2dc7bfb2ea65d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29121)

  **Форма вызова [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29121):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29114)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93d4605cb708bae3).

  <a id="reading-method-capi_93d4605cb708bae3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29132)

  **Форма вызова [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29132):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29125)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1447aa2fc6f5762b).

  <a id="reading-method-capi_1447aa2fc6f5762b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29099)

  **Форма вызова [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29099):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:29092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29092)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_810188a857e656bb).

  <a id="reading-method-capi_810188a857e656bb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29143)

  **Форма вызова [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29143):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:29136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29136)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bd33570d632c5bb7).

  <a id="reading-method-capi_bd33570d632c5bb7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29154)

  **Форма вызова [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29154):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:29147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4ad5a8355bccb5f).

  <a id="reading-method-capi_e4ad5a8355bccb5f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29165)

  **Форма вызова [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29165):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:29158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29158)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb5a418e38a6c4dc).

  <a id="reading-method-capi_bb5a418e38a6c4dc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29176)

  **Форма вызова [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29176):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:29169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29169)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88e8cb1cd59e35c6).

  <a id="reading-method-capi_88e8cb1cd59e35c6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29187)

  **Форма вызова [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29187):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29180)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_048b0649a5b819b4).

  <a id="reading-method-capi_048b0649a5b819b4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29198)

  **Форма вызова [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29198):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-72) · [LMX adapter: document.lm2:29191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c05700b3c33bb5db).

  <a id="reading-method-capi_c05700b3c33bb5db"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28985)

  **Форма вызова [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28985):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:28978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28978)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a6359f6226d10801).

  <a id="reading-method-capi_a6359f6226d10801"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28996)

  **Форма вызова [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28996):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:28989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28989)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1feda9872e30cb5).

  <a id="reading-method-capi_a1feda9872e30cb5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29007)

  **Форма вызова [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29007):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-69) · [LMX adapter: document.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29000)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28f2d2b90243a398).

  <a id="reading-method-capi_28f2d2b90243a398"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28974)

  **Форма вызова [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28974):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:28967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28967)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fe3c955b486c20e4).

  <a id="reading-method-capi_fe3c955b486c20e4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29018)

  **Форма вызова [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29018):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:29011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29011)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5b74775b0491fe4).

  <a id="reading-method-capi_a5b74775b0491fe4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29029)

  **Форма вызова [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29029):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:29022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29022)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64a5e0daeb352054).

  <a id="reading-method-capi_64a5e0daeb352054"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29040)

  **Форма вызова [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29040):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:29033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29033)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_87781663236e25e8).

  <a id="reading-method-capi_87781663236e25e8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29051)

  **Форма вызова [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29051):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29044)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3c3201529f8a0d5).

  <a id="reading-method-capi_a3c3201529f8a0d5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29062)

  **Форма вызова [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29062):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70ef1e8a7c10e6b0).

  <a id="reading-method-capi_70ef1e8a7c10e6b0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29073)

  **Форма вызова [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29073):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:29066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-29066)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_027d2b6b63600135).

  <a id="reading-method-capi_027d2b6b63600135"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

### Встроенные объекты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name`, `value`, `data` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `col`, `alt`, `tab_index`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document.dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27306)

  **Форма вызова [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27306):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-18) · [LMX adapter: document.lm2:27299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27299)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e95fbe12f3290871).

  <a id="reading-method-capi_e95fbe12f3290871"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27317)

  **Форма вызова [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27317):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:27310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27310)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4277c81cb894bd6).

  <a id="reading-method-capi_e4277c81cb894bd6"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L27328)

  **Форма вызова [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L27328):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:27321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27321)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc25afaabdd380c9).

  <a id="reading-method-capi_bc25afaabdd380c9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L27350)

  **Форма вызова [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L27350):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:27343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27343)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_26ec02615962639b).

  <a id="reading-method-capi_26ec02615962639b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L27339)

  **Форма вызова [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L27339):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:27332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a583943cfc63ab5).

  <a id="reading-method-capi_7a583943cfc63ab5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27361)

  **Форма вызова [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27361):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:27354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27354)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_48f040743750322d).

  <a id="reading-method-capi_48f040743750322d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L27283)

  **Форма вызова [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L27283):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  **Реализация C:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-198)

  Источник: [html_applet_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-73) · [LMX adapter: document.lm2:27276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27276)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_585c9fdc5a49fa5b).

  <a id="reading-method-capi_585c9fdc5a49fa5b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27372)

  **Форма вызова [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27372):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:27365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27365)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8614e609e670469f).

  <a id="reading-method-capi_8614e609e670469f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L27383)

  **Форма вызова [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L27383):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:27376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27376)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0bb63b174e980f5).

  <a id="reading-method-capi_b0bb63b174e980f5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L27294)

  **Форма вызова [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L27294):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  **Реализация C:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-212)

  Источник: [html_applet_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-79) · [LMX adapter: document.lm2:27287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27287)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67cb26c0d6c2de64).

  <a id="reading-method-capi_67cb26c0d6c2de64"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27394)

  **Форма вызова [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27394):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  <a id="worked-capi_e1ad37c830d5739a"></a>
  **Пример на LMX · `dom_html_applet_element_get_width`**

  Вызовем `dom_html_applet_element_get_width` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_applet_element_get_width(applet width)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:27387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27387)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e1ad37c830d5739a).

  <a id="reading-method-capi_e1ad37c830d5739a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27183)

  **Форма вызова [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27183):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-21) · [LMX adapter: document.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27176)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8e447bcad59c5c8).

  <a id="reading-method-capi_f8e447bcad59c5c8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27194)

  **Форма вызова [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27194):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27187)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e83b2d16d33e357a).

  <a id="reading-method-capi_e83b2d16d33e357a"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L27205)

  **Форма вызова [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L27205):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:27198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27198)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_201b8602c517d595).

  <a id="reading-method-capi_201b8602c517d595"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L27227)

  **Форма вызова [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L27227):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:27220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27220)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c87a0c604cf82a3).

  <a id="reading-method-capi_1c87a0c604cf82a3"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L27216)

  **Форма вызова [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L27216):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:27209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27209)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a14110a672df7ca7).

  <a id="reading-method-capi_a14110a672df7ca7"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27238)

  **Форма вызова [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27238):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:27231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27231)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b1bbf46a58e38d2).

  <a id="reading-method-capi_0b1bbf46a58e38d2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L27406)

  **Форма вызова [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L27406):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  **Реализация C:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-205)

  Источник: [html_applet_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-76) · [LMX adapter: document.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27399)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e549f659607dadfc).

  <a id="reading-method-capi_e549f659607dadfc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27249)

  **Форма вызова [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27249):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27242)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c302ac4cb9e1a77b).

  <a id="reading-method-capi_c302ac4cb9e1a77b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L27260)

  **Форма вызова [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L27260):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:27253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27253)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d448f128c2005fc).

  <a id="reading-method-capi_2d448f128c2005fc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L27417)

  **Форма вызова [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L27417):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  **Реализация C:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-219)

  Источник: [html_applet_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-82) · [LMX adapter: document.lm2:27410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27410)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7b45e36b30f1d71).

  <a id="reading-method-capi_f7b45e36b30f1d71"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27271)

  **Форма вызова [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27271):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=ru#line-69) · [LMX adapter: document.lm2:27264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-27264)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_033e9387b1a93a81).

  <a id="reading-method-capi_033e9387b1a93a81"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L28325)

  **Форма вызова [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L28325):**

  ```lm2
  document.dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-170) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  Источник: [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-170) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d78ec3df0e4ddb0).

  <a id="reading-method-capi_3d78ec3df0e4ddb0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L28331)

  **Форма вызова [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L28331):**

  ```lm2
  document.dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-140) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  Источник: [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-140) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b86a4433545359bb).

  <a id="reading-method-capi_b86a4433545359bb"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L28343)

  **Форма вызова [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L28343):**

  ```lm2
  document.dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  **Реализация в заголовке:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-130) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  Источник: [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-130) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d54578bfff6911d).

  <a id="reading-method-capi_4d54578bfff6911d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30730)

  **Форма вызова [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30730):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-30) · [LMX adapter: document.lm2:30723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30723)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2842094c11291b9).

  <a id="reading-method-capi_a2842094c11291b9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L30741)

  **Форма вызова [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L30741):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-36) · [LMX adapter: document.lm2:30734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30734)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13be4bffc367081e).

  <a id="reading-method-capi_13be4bffc367081e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30752)

  **Форма вызова [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30752):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-42) · [LMX adapter: document.lm2:30745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30745)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_398c693a057404de).

  <a id="reading-method-capi_398c693a057404de"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L30774)

  **Форма вызова [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L30774):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-24) · [LMX adapter: document.lm2:30767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30767)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55ede9614fdf5094).

  <a id="reading-method-capi_55ede9614fdf5094"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L30763)

  **Форма вызова [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L30763):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-48) · [LMX adapter: document.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30756)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16950719823a6fa2).

  <a id="reading-method-capi_16950719823a6fa2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L30785)

  **Форма вызова [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L30785):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-54) · [LMX adapter: document.lm2:30778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30778)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17f4bd675617e476).

  <a id="reading-method-capi_17f4bd675617e476"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30706)

  **Форма вызова [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30706):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  **Реализация C:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-286)

  Источник: [html_object_element.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-126) · [LMX adapter: document.lm2:30698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30698) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=ru#line-39) · [LMX adapter: document.lm2:30698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30698)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2be378bc177468d9).

  <a id="reading-method-capi_2be378bc177468d9"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L30796)

  **Форма вызова [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L30796):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-60) · [LMX adapter: document.lm2:30789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30789)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0407533a87107d31).

  <a id="reading-method-capi_0407533a87107d31"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L30693)

  **Форма вызова [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L30693):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  **Реализация C:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-246)

  Источник: [html_object_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-66) · [LMX adapter: document.lm2:30686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30686)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5c8ddff79c1b447).

  <a id="reading-method-capi_c5c8ddff79c1b447"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30807)

  **Форма вызова [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30807):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-72) · [LMX adapter: document.lm2:30800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30800)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a60761464e4e066).

  <a id="reading-method-capi_3a60761464e4e066"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30659)

  **Форма вызова [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30659):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  **Реализация C:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-204)

  Источник: [html_object_element.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-108) · [LMX adapter: document.lm2:30652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30652)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cfe511fbca34bd21).

  <a id="reading-method-capi_cfe511fbca34bd21"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30818)

  **Форма вызова [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30818):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-78) · [LMX adapter: document.lm2:30811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30811)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f512721edaa8532e).

  <a id="reading-method-capi_f512721edaa8532e"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L30829)

  **Форма вызова [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L30829):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-84) · [LMX adapter: document.lm2:30822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30822)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c2c26b4e5336b81).

  <a id="reading-method-capi_5c2c26b4e5336b81"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30670)

  **Форма вызова [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30670):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  **Реализация C:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-232)

  Источник: [html_object_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-114) · [LMX adapter: document.lm2:30663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30663)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d49732ad2012a1c5).

  <a id="reading-method-capi_d49732ad2012a1c5"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30840)

  **Форма вызова [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30840):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-90) · [LMX adapter: document.lm2:30833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30833)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_259e17b97aa8432f).

  <a id="reading-method-capi_259e17b97aa8432f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30851)

  **Форма вызова [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30851):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-96) · [LMX adapter: document.lm2:30844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30844)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd53723288836a62).

  <a id="reading-method-capi_fd53723288836a62"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30681)

  **Форма вызова [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30681):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  **Реализация C:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-218)

  Источник: [html_object_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-120) · [LMX adapter: document.lm2:30674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30674)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_545d02f402d0fe8f).

  <a id="reading-method-capi_545d02f402d0fe8f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30862)

  **Форма вызова [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30862):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-102) · [LMX adapter: document.lm2:30855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30855)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_320991ecd1590978).

  <a id="reading-method-capi_320991ecd1590978"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30515)

  **Форма вызова [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30515):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-33) · [LMX adapter: document.lm2:30508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30508)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_da5db566effda1d8).

  <a id="reading-method-capi_da5db566effda1d8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L30526)

  **Форма вызова [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L30526):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-39) · [LMX adapter: document.lm2:30519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30519)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4fb71d98ea3ce46).

  <a id="reading-method-capi_f4fb71d98ea3ce46"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30537)

  **Форма вызова [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30537):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-45) · [LMX adapter: document.lm2:30530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30530)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92469c796b6ff96d).

  <a id="reading-method-capi_92469c796b6ff96d"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L30559)

  **Форма вызова [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L30559):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-27) · [LMX adapter: document.lm2:30552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30552)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7215c826d99e40b).

  <a id="reading-method-capi_a7215c826d99e40b"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L30548)

  **Форма вызова [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L30548):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-51) · [LMX adapter: document.lm2:30541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30541)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47f2b12cf3e0f2c4).

  <a id="reading-method-capi_47f2b12cf3e0f2c4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L30570)

  **Форма вызова [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L30570):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-57) · [LMX adapter: document.lm2:30563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30563)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8254ee7065b1c4ce).

  <a id="reading-method-capi_8254ee7065b1c4ce"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L30581)

  **Форма вызова [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L30581):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-63) · [LMX adapter: document.lm2:30574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30574)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e40494dda87b8690).

  <a id="reading-method-capi_e40494dda87b8690"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L30503)

  **Форма вызова [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L30503):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  **Реализация C:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-253)

  Источник: [html_object_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-69) · [LMX adapter: document.lm2:30496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30496)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_977989ab3a244f45).

  <a id="reading-method-capi_977989ab3a244f45"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30592)

  **Форма вызова [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30592):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-75) · [LMX adapter: document.lm2:30585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30585)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d66c1efe398f7950).

  <a id="reading-method-capi_d66c1efe398f7950"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30874)

  **Форма вызова [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30874):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  **Реализация C:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-211)

  Источник: [html_object_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-111) · [LMX adapter: document.lm2:30867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30867)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d43ed3cfdb9b044).

  <a id="reading-method-capi_6d43ed3cfdb9b044"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30603)

  **Форма вызова [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30603):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-81) · [LMX adapter: document.lm2:30596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30596)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff4b325b906e02b8).

  <a id="reading-method-capi_ff4b325b906e02b8"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L30614)

  **Форма вызова [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L30614):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-87) · [LMX adapter: document.lm2:30607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30607)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f72ad3ccabdab38).

  <a id="reading-method-capi_0f72ad3ccabdab38"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30885)

  **Форма вызова [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30885):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  **Реализация C:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-239)

  Источник: [html_object_element.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-117) · [LMX adapter: document.lm2:30878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30878)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46c8aed4972cfabc).

  <a id="reading-method-capi_46c8aed4972cfabc"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30625)

  **Форма вызова [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30625):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-93) · [LMX adapter: document.lm2:30618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30618)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_130cc9f7adec57be).

  <a id="reading-method-capi_130cc9f7adec57be"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30636)

  **Форма вызова [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30636):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-99) · [LMX adapter: document.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30629)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6cdd4867e13fad46).

  <a id="reading-method-capi_6cdd4867e13fad46"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30896)

  **Форма вызова [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30896):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  **Реализация C:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-225)

  Источник: [html_object_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-123) · [LMX adapter: document.lm2:30889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30889)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e894325f432c4106).

  <a id="reading-method-capi_e894325f432c4106"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30647)

  **Форма вызова [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30647):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=ru#line-105) · [LMX adapter: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-30640)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_083c827596cc8a08).

  <a id="reading-method-capi_083c827596cc8a08"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31361)

  **Форма вызова [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31361):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-17) · [LMX adapter: document.lm2:31354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31354)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_686bb1682e00f2a2).

  <a id="reading-method-capi_686bb1682e00f2a2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31372)

  **Форма вызова [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31372):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-23) · [LMX adapter: document.lm2:31365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31365)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5e9f4f3c793d490).

  <a id="reading-method-capi_c5e9f4f3c793d490"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31339)

  **Форма вызова [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31339):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-29) · [LMX adapter: document.lm2:31332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31332)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff15db6b376d8f6f).

  <a id="reading-method-capi_ff15db6b376d8f6f"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L31350)

  **Форма вызова [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L31350):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-35) · [LMX adapter: document.lm2:31343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31343)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7bd58ba8e5fd4af).

  <a id="reading-method-capi_e7bd58ba8e5fd4af"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31327)

  **Форма вызова [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31327):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-20) · [LMX adapter: document.lm2:31320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31320)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1fa0071ee2ee6958).

  <a id="reading-method-capi_1fa0071ee2ee6958"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31294)

  **Форма вызова [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31294):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-26) · [LMX adapter: document.lm2:31287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31287)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4a15f00f5a709c0).

  <a id="reading-method-capi_e4a15f00f5a709c0"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31305)

  **Форма вызова [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31305):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-32) · [LMX adapter: document.lm2:31298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31298)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d0c4450e4a2e349).

  <a id="reading-method-capi_2d0c4450e4a2e349"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L31316)

  **Форма вызова [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L31316):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=ru#line-38) · [LMX adapter: document.lm2:31309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-31309)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_248a8758a30142cf).

  <a id="reading-method-capi_248a8758a30142cf"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
