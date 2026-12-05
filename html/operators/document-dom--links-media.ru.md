# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8443)
- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8455)
- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8467)
- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8480)
- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8493)
- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8506)
- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8519)
- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8532)
- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8545)
- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8558)
- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8571)
- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8584)
- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8597)
- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8610)
- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8623)
- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8636)
- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8649)
- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8662)
- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8675)
- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8688)
- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8701)
- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8714)
- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8727)
- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8740)
- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8753)
- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8766)
- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9065)
- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9078)
- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9091)
- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9104)
- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9117)
- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9130)
- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9143)
- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9156)
- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9169)
- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9182)
- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9195)
- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9208)
- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9221)
- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9234)
- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9247)
- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9260)
- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12347)
- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12360)
- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12373)
- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12386)
- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12399)
- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12412)
- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12425)
- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12438)
- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12451)
- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12464)
- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12477)
- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12490)
- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12503)
- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12516)
- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12529)
- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12542)
- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12555)
- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12568)

### Изображения и карты ссылок

| Аргументы | Назначение и использование |
| --- | --- |
| `image`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `src`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `alt`, `long_desc`, `areas` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11324)
- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11337)
- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11350)
- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11363)
- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11376)
- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11389)
- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11402)
- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11415)
- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11428)
- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11441)
- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11454)
- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11467)
- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11480)
- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11493)
- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11506)
- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11519)
- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11532)
- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11545)
- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11558)
- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11571)
- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11584)
- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11597)
- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11610)
- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11623)
- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12581)
- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12594)
- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12607)

### Фреймы

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `src`, `name` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `long_desc`, `no_resize`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10596)
- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10609)
- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10622)
- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10635)
- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10648)
- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10661)
- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10674)
- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10687)
- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10700)
- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10713)
- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10726)
- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10739)
- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10752)
- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10765)
- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10778)
- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10791)
- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10804)
- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10817)
- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10830)
- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10843)
- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10856)
- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11051)
- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11064)
- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11077)
- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11090)
- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11103)
- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11116)
- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11129)
- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11142)
- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11155)
- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11168)
- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11181)
- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11194)
- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11207)
- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11220)
- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11233)
- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11246)
- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11259)
- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11272)
- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11285)
- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11298)
- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11311)

### Встроенные объекты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name`, `value`, `data` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `col`, `alt`, `tab_index`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8779)
- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8792)
- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8805)
- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8818)
- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8831)
- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8844)
- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8857)
- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8870)
- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8883)
- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8896)
- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8909)
- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8922)
- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8935)
- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8948)
- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8961)
- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8974)
- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8987)
- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9000)
- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9013)
- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9026)
- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9039)
- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9052)
- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9948)
- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9961)
- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10040)
- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12802)
- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12815)
- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12828)
- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12841)
- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12854)
- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12867)
- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12880)
- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12893)
- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12906)
- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12932)
- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12945)
- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12958)
- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12971)
- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12984)
- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12997)
- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13010)
- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13023)
- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13036)
- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13049)
- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13062)
- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13075)
- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13088)
- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13101)
- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13114)
- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13127)
- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13140)
- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13153)
- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13166)
- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13179)
- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13192)
- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13205)
- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13218)
- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13231)
- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13244)
- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13257)
- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13686)
- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13699)
- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13712)
- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13725)
- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13738)
- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13751)
- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13764)
- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13777)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
