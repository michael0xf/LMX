# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L31754) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L34098)
- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L34103)
- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L32981)
- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L32997)
- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L33013)
- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L33029)
- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L33045)
- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33061)
- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L33077)
- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L33093)
- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L33109)
- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33125)
- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L33136)
- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33152)
- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L32986)
- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L33002)
- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L33018)
- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L33034)
- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L33050)
- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33066)
- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L33082)
- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L33098)
- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L33114)
- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32504)
- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L33141)
- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33157)
- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33334)
- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L33350)
- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L33366)
- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L33382)
- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L34861)
- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L33398)
- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33414)
- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L33425)
- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33339)
- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L33355)
- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L33371)
- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L33387)
- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L31939)
- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L33403)
- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32537)
- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L33430)
- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L34310)
- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34517)
- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L34628)
- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L34644)
- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L34772)
- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L34921)
- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L34937)
- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L35043)
- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35095)
- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L34315)
- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31896)
- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L34633)
- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L34649)
- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L34777)
- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L34926)
- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L34942)
- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L35048)
- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35100)

### Изображения и карты ссылок

| Аргументы | Назначение и использование |
| --- | --- |
| `image`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `src`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `alt`, `long_desc`, `areas` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L36161)
- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L36177)
- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L36193)
- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L36209)
- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L36220)
- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L34703)
- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L36231)
- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L36247)
- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L36263)
- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L36279)
- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L36295)
- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L36306)
- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L36166)
- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L36182)
- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L36198)
- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32592)
- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L32603)
- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L31917)
- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L36236)
- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L36252)
- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L36268)
- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L36284)
- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L32614)
- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32625)
- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L34244)
- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34825)
- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34830)

### Фреймы

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `src`, `name` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `long_desc`, `no_resize`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L34463)
- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L35504)
- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L34746)
- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L35610)
- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L35636)
- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L35672)
- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L34872)
- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L35903)
- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L35945)
- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L35509)
- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L34751)
- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L35615)
- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L35641)
- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L35677)
- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L31950)
- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L35908)
- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L35950)
- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34400)
- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L35882)
- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34405)
- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L35887)
- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35306)
- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L34468)
- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L35514)
- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L35530)
- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L34756)
- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L35620)
- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L35646)
- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L35682)
- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L35913)
- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L35955)
- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L36104)
- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L35311)
- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L35519)
- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L35535)
- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L34761)
- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L35625)
- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L35651)
- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L35687)
- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L35918)
- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L35960)
- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L36109)

### Встроенные объекты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `name`, `value`, `data` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Адрес ресурса, цель перехода или параметры встроенного объекта. Эти значения читаются/записываются как свойства элемента DOM. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Размеры, отступы и оформление элемента; coords/shape задают область изображения со ссылкой. |
| `col`, `alt`, `tab_index`, `content_document` | Доступность и текстовое описание, запрет перехода/изменения размера либо возвращаемый документ/коллекция вложенного содержимого. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33168)
- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L33184)
- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L33200)
- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L33216)
- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L33232)
- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33248)
- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L33264)
- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33275)
- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L33291)
- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L33307)
- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33318)
- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33173)
- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L33189)
- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L33205)
- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L33221)
- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L33237)
- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33253)
- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L32515)
- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33280)
- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L33296)
- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L32526)
- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33323)
- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L33706)
- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L33711)
- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L33721)
- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L36965)
- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L36981)
- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L36997)
- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L37013)
- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L37029)
- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L37045)
- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L37061)
- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L37072)
- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L34495)
- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L37093)
- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L37109)
- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L37120)
- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L37136)
- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L37152)
- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L37163)
- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L37179)
- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L37195)
- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L37211)
- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L36970)
- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L36986)
- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L37002)
- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L37018)
- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L37034)
- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L37050)
- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L37077)
- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31874)
- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L37098)
- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L32680)
- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L37125)
- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L37141)
- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32691)
- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L37168)
- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L37184)
- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L32702)
- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L37216)
- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L35692)
- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L36077)
- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L35182)
- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L35208)
- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L35697)
- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35115)
- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L35187)
- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L35213)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
