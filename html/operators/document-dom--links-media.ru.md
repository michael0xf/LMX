# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L26473) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36483)

  Размытие этого элемента управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36483):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-221)

  Источник: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_899d4ab586609ca0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36490)

  Сосредоточьте этот элемент управления

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36490):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-241)

  Источник: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_747f18fe5a8e37c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27918)

  **Форма вызова [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27918):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c45c5ffdbfbd5c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27929)

  **Форма вызова [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27929):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4f1462c341834bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27940)

  **Форма вызова [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27940):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_355d77c67ba554e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27951)

  **Форма вызова [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27951):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5459aca86bea2ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27962)

  **Форма вызова [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27962):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e8fb38519187c830).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27973)

  **Форма вызова [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27973):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f9d651d32e5c2ff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27984)

  **Форма вызова [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27984):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1a2c6b1c8d41201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27995)

  **Форма вызова [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27995):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fa9f4a74b0488dd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28006)

  **Форма вызова [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28006):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4b89147f3a5392be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27906)

  **Форма вызова [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27906):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-200)

  Источник: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0eb7a4ce7d8640eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28017)

  **Форма вызова [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28017):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cd0115015592ee57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28028)

  **Форма вызова [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28028):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-151)

  Источник: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b2bc7b3ae7efa669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27784)

  **Форма вызова [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27784):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-188) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_277659759e5e58ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27795)

  **Форма вызова [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27795):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-189) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_12a9a37f24897d22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27806)

  **Форма вызова [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27806):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-190) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_459926aefd8fd8f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27817)

  **Форма вызова [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27817):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-191) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a541bb40c3b0806a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27828)

  **Форма вызова [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27828):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-192) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1686f7517785dcae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27839)

  **Форма вызова [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27839):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-193) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28b9cc11300b2b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27850)

  **Форма вызова [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27850):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-194) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cb1031319d69cb53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27861)

  **Форма вызова [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27861):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-195) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_345bf7461453cf5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27872)

  **Форма вызова [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27872):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-196) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1957f6786cf5ce22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28040)

  **Форма вызова [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28040):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-207)

  Источник: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4ec0da3f1e2196a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27883)

  **Форма вызова [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27883):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-197) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9c2440feae9c2cfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27894)

  **Форма вызова [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27894):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-198) · [тело макроса: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=ru#line-168)

  Источник: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fec46ff5595e952e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28407)

  **Форма вызова [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28407):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_525c3b81f1460a7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28418)

  **Форма вызова [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28418):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e254de453bfd0fc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28429)

  **Форма вызова [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28429):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c3c2bd8055644647).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28440)

  **Форма вызова [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28440):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e90d15f423aed1a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28395)

  Получите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28395):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-94)

  Источник: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_68a6dc2cd760a53b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28451)

  **Форма вызова [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28451):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7fabd8da10472cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28381)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28381):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-122)

  Источник: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_769a1e7e35b3fcea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28462)

  **Форма вызова [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28462):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-206)

  Источник: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_145165345fde7088).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28312)

  **Форма вызова [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28312):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-243) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d8f79ee46a59a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28323)

  **Форма вызова [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28323):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-244) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_65cc76a2bd0be029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28334)

  **Форма вызова [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28334):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-245) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_10e8b9baecd7fbe0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28345)

  **Форма вызова [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28345):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-246) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8e7b31164993952b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28300)

  Установите свойство no_href.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28300):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-108)

  Источник: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_757fb3bdfb587d7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28356)

  **Форма вызова [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28356):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-247) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d6f4603bf387b11d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28476)

  Установите свойство tab_index.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28476):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-136)

  Источник: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9623214bc527cb72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28367)

  **Форма вызова [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28367):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-248) · [тело макроса: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=ru#line-223)

  Источник: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_19e3504ee22a92d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31073)

  **Форма вызова [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31073):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ceb51e58f3a0c9b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31061)

  Получить инвалидное имущество

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31061):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-95)

  Источник: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7da1ed8c9cd5c8e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31084)

  **Форма вызова [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31084):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2a5d5be5f32e7f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31095)

  **Форма вызова [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31095):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52919d4f14701941).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31106)

  **Форма вызова [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31106):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_aefe105bb496c3de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31117)

  **Форма вызова [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31117):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f480c82c7595279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31128)

  **Форма вызова [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31128):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_75dbc5adb35feaef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31139)

  **Форма вызова [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31139):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c7125f17f4940eab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31150)

  **Форма вызова [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31150):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4a1ce7a8f921027d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30970)

  **Форма вызова [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30970):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-214) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_abf16f58a7222a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30958)

  Установить отключенное свойство

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30958):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-109)

  Источник: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a255db1e79acb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30981)

  **Форма вызова [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30981):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-215) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_38a94e49a11de336).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30992)

  **Форма вызова [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30992):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-216) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_96ad213cb6e9453a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31003)

  **Форма вызова [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31003):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-217) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f1cd2519116c12fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31014)

  **Форма вызова [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31014):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-218) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9eb0e54bab615c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31025)

  **Форма вызова [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31025):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-219) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a32e0766f7960cad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31036)

  **Форма вызова [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31036):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-220) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_23b282b9bf008455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31047)

  **Форма вызова [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31047):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-221) · [тело макроса: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=ru#line-179)

  Источник: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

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

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30267)

  **Форма вызова [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30267):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4e59ab68e8ad3d79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30278)

  **Форма вызова [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30278):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_270ae065e89b3a5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30289)

  **Форма вызова [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30289):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d67268888aa1406d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30208)

  **Форма вызова [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30208):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-196)

  Источник: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5dbd08a5802f8f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30219)

  **Форма вызова [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30219):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-210)

  Источник: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70628f97947afbf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30255)

  Получите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30255):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-259)

  Источник: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6bfc9964ffe6aa22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30300)

  **Форма вызова [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30300):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6a9bfbc1f91a6289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30311)

  **Форма вызова [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30311):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1bcc6c8a1584e411).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30322)

  **Форма вызова [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30322):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7fbd190f9ffd8440).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30333)

  **Форма вызова [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30333):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-151)

  Источник: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2356923ddb028de1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30230)

  **Форма вызова [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30230):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-224)

  Источник: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_657f2fa93ffc765c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30241)

  **Форма вызова [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30241):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-238)

  Источник: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3b29c50e550657ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30130)

  **Форма вызова [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30130):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-189) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e829e32044e877d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30141)

  **Форма вызова [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30141):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-190) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_873a69dfdc8a3147).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30152)

  **Форма вызова [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30152):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-191) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4c35775acd8e41df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Форма вызова [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-203)

  Источник: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6271f66bb712f65f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30082)

  **Форма вызова [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30082):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-217)

  Источник: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5f17c7e3146e84d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30118)

  Установите свойство is_map.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30118):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-273)

  Источник: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_49c47008ed6c8ad9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30163)

  **Форма вызова [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30163):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-192) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_44fe7d51fb490555).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30174)

  **Форма вызова [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30174):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-188) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_52d897eb37042889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30185)

  **Форма вызова [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30185):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-193) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0c360c6e7ccb9466).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30196)

  **Форма вызова [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30196):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-194) · [тело макроса: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-168)

  Источник: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ba920c62b60384cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30093)

  **Форма вызова [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30093):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-231)

  Источник: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b9fac7d69d80931e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30104)

  **Форма вызова [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30104):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=ru#line-245)

  Источник: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bf01553d280e449b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31176)

  Получить собственность на территории

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31176):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-213)

  Источник: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d0798b1968b3f98f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31188)

  **Форма вызова [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31188):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-153)

  Источник: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6af88a98190ca9c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31162)

  **Форма вызова [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31162):**

  ```lm2
  document\dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-190) · [тело макроса: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=ru#line-170)

  Источник: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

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

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29579)

  **Форма вызова [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29579):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-223)

  Источник: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_95730103e6e00902).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29602)

  **Форма вызова [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29602):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9531d9e1230ee56f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29591)

  **Форма вызова [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29591):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1450ffecbc2dadf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29613)

  **Форма вызова [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29613):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4b79445e6feb6b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29624)

  **Форма вызова [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29624):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9b2558f25b1e4077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29635)

  **Форма вызова [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29635):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cab28fb174e148d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29566)

  Получите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29566):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-94)

  Источник: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_24cebd5d3228323e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29646)

  **Форма вызова [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29646):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f78c74dc371f36d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29657)

  **Форма вызова [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29657):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-178)

  Источник: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7672d615ad4cd300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29497)

  **Форма вызова [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29497):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-218) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_72886db98b1e9540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29486)

  **Форма вызова [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29486):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-215) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5050c28d6db130b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29508)

  **Форма вызова [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29508):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-220) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5deb98598541e078).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29519)

  **Форма вызова [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29519):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-219) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b4d6d1af58a17167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29530)

  **Форма вызова [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29530):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-216) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0de56843edd022b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29474)

  Установите свойство no_resize.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29474):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-108)

  Источник: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7125bfbb82eca3ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29541)

  **Форма вызова [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29541):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-221) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9392a28ee25c092a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29552)

  **Форма вызова [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29552):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-217) · [тело макроса: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=ru#line-195)

  Источник: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b1c353ac0edb6c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29692)

  **Форма вызова [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29692):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_60dbdcf2520fa3b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29703)

  **Форма вызова [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29703):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-150)

  Источник: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_11dbe57f0d2cd84b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29669)

  **Форма вызова [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29669):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-188) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50adab5fbbfd110c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29680)

  **Форма вызова [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29680):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-187) · [тело макроса: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=ru#line-167)

  Источник: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_9545585bb9ffce9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29971)

  **Форма вызова [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29971):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_50cee3c4d4c2950b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29948)

  Получите свойство content_document.

  **Результат:** DOM_NO_ERR в случае успеха, dom_exception в случае неудачи.

  **Форма вызова [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29948):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-206)

  Источник: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e9d2dc7bfb2ea65d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29982)

  **Форма вызова [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29982):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_93d4605cb708bae3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29993)

  **Форма вызова [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29993):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1447aa2fc6f5762b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29960)

  **Форма вызова [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29960):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_810188a857e656bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30004)

  **Форма вызова [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30004):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bd33570d632c5bb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30015)

  **Форма вызова [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30015):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4ad5a8355bccb5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30026)

  **Форма вызова [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30026):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bb5a418e38a6c4dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30037)

  **Форма вызова [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30037):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_88e8cb1cd59e35c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30048)

  **Форма вызова [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30048):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_048b0649a5b819b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30059)

  **Форма вызова [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30059):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-150)

  Источник: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c05700b3c33bb5db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29846)

  **Форма вызова [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29846):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-188) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a6359f6226d10801).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29857)

  **Форма вызова [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29857):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-194) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a1feda9872e30cb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29868)

  **Форма вызова [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29868):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-196) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_28f2d2b90243a398).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29835)

  **Форма вызова [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29835):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-187) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fe3c955b486c20e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29879)

  **Форма вызова [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29879):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-192) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a5b74775b0491fe4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29890)

  **Форма вызова [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29890):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-191) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_64a5e0daeb352054).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29901)

  **Форма вызова [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29901):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-189) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_87781663236e25e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29912)

  **Форма вызова [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29912):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-193) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a3c3201529f8a0d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29923)

  **Форма вызова [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29923):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-190) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_70ef1e8a7c10e6b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29934)

  **Форма вызова [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29934):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-195) · [тело макроса: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=ru#line-167)

  Источник: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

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

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175)

  **Форма вызова [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e95fbe12f3290871).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28186)

  **Форма вызова [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28186):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4277c81cb894bd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28197)

  **Форма вызова [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28197):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_bc25afaabdd380c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28219)

  **Форма вызова [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28219):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_26ec02615962639b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28208)

  **Форма вызова [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28208):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_7a583943cfc63ab5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28230)

  **Форма вызова [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28230):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_48f040743750322d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28152)

  **Форма вызова [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28152):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-198)

  Источник: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_585c9fdc5a49fa5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28241)

  **Форма вызова [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28241):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8614e609e670469f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28252)

  **Форма вызова [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28252):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b0bb63b174e980f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28163)

  **Форма вызова [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28163):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-212)

  Источник: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_67cb26c0d6c2de64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28263)

  **Форма вызова [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28263):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-151)

  Источник: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e1ad37c830d5739a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28052)

  **Форма вызова [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28052):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-188) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f8e447bcad59c5c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28063)

  **Форма вызова [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28063):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-189) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e83b2d16d33e357a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28074)

  **Форма вызова [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28074):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-190) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_201b8602c517d595).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28096)

  **Форма вызова [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28096):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-191) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1c87a0c604cf82a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28085)

  **Форма вызова [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28085):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-192) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a14110a672df7ca7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28107)

  **Форма вызова [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28107):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-193) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0b1bbf46a58e38d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28275)

  **Форма вызова [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28275):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-205)

  Источник: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e549f659607dadfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28118)

  **Форма вызова [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28118):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-194) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c302ac4cb9e1a77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28129)

  **Форма вызова [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28129):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-195) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d448f128c2005fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28286)

  **Форма вызова [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28286):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-219)

  Источник: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f7b45e36b30f1d71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28140)

  **Форма вызова [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28140):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-196) · [тело макроса: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=ru#line-168)

  Источник: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_033e9387b1a93a81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29190)

  **Форма вызова [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29190):**

  ```lm2
  document\dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-170)

  Источник: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3d78ec3df0e4ddb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29196)

  **Форма вызова [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29196):**

  ```lm2
  document\dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-140)

  Источник: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_b86a4433545359bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29208)

  **Форма вызова [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29208):**

  ```lm2
  document\dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=ru#line-130)

  Источник: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_4d54578bfff6911d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31591)

  **Форма вызова [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31591):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a2842094c11291b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31602)

  **Форма вызова [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31602):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_13be4bffc367081e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_archive](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31613)

  **Форма вызова [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31613):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_398c693a057404de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_border](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31635)

  **Форма вызова [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31635):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_55ede9614fdf5094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_code](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31624)

  **Форма вызова [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31624):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_16950719823a6fa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_code_base](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31646)

  **Форма вызова [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31646):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_17f4bd675617e476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_code_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31567)

  **Форма вызова [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31567):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-286)

  Источник: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2be378bc177468d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_content_document](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126)

- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31657)

  **Форма вызова [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31657):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0407533a87107d31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_data](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31554)

  **Форма вызова [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31554):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-246)

  Источник: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5c8ddff79c1b447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_declare](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31668)

  **Форма вызова [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31668):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_3a60761464e4e066).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_height](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31520)

  **Форма вызова [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31520):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-204)

  Источник: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_cfe511fbca34bd21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_hspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31679)

  **Форма вызова [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31679):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f512721edaa8532e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31690)

  **Форма вызова [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31690):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_5c2c26b4e5336b81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_standby](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31531)

  **Форма вызова [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31531):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-232)

  Источник: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d49732ad2012a1c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31701)

  **Форма вызова [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31701):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_259e17b97aa8432f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31712)

  **Форма вызова [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31712):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_fd53723288836a62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31542)

  **Форма вызова [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31542):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-218)

  Источник: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_545d02f402d0fe8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_vspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31723)

  **Форма вызова [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31723):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-153)

  Источник: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_320991ecd1590978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_get_width](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31376)

  **Форма вызова [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31376):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-191) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_da5db566effda1d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31387)

  **Форма вызова [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31387):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-192) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_f4fb71d98ea3ce46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_archive](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31398)

  **Форма вызова [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31398):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-193) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_92469c796b6ff96d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_border](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31420)

  **Форма вызова [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31420):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-190) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_a7215c826d99e40b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_code](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31409)

  **Форма вызова [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31409):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-194) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_47f2b12cf3e0f2c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_code_base](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31431)

  **Форма вызова [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31431):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-195) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_8254ee7065b1c4ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_code_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31442)

  **Форма вызова [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31442):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-196) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e40494dda87b8690).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_data](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31364)

  **Форма вызова [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31364):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-253)

  Источник: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_977989ab3a244f45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_declare](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31453)

  **Форма вызова [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31453):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-197) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_d66c1efe398f7950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_height](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31735)

  **Форма вызова [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31735):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-211)

  Источник: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6d43ed3cfdb9b044).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_hspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31464)

  **Форма вызова [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31464):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-198) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff4b325b906e02b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31475)

  **Форма вызова [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31475):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-199) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_0f72ad3ccabdab38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_standby](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31746)

  **Форма вызова [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31746):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-239)

  Источник: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_46c8aed4972cfabc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31486)

  **Форма вызова [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31486):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-200) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_130cc9f7adec57be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31497)

  **Форма вызова [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31497):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-201) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_6cdd4867e13fad46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31757)

  **Форма вызова [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31757):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-225)

  Источник: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e894325f432c4106).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_vspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31508)

  **Форма вызова [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31508):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-202) · [тело макроса: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=ru#line-170)

  Источник: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_083c827596cc8a08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom: dom_html_object_element_set_width](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32222)

  **Форма вызова [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32222):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_686bb1682e00f2a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32233)

  **Форма вызова [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32233):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_c5e9f4f3c793d490).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32200)

  **Форма вызова [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32200):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_ff15db6b376d8f6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32211)

  **Форма вызова [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32211):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-150)

  Источник: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e7bd58ba8e5fd4af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32188)

  **Форма вызова [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32188):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-186) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_1fa0071ee2ee6958).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32155)

  **Форма вызова [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32155):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-187) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_e4a15f00f5a709c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32166)

  **Форма вызова [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32166):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-188) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_2d0c4450e4a2e349).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32177)

  **Форма вызова [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32177):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-189) · [тело макроса: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=ru#line-167)

  Источник: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#method-capi_248a8758a30142cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Document Object Model](https://ru.wikipedia.org/wiki/Document_Object_Model) · [Репозиторий: libdom](https://github.com/netsurf-browser/libdom)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
