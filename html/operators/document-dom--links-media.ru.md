# Ссылки, изображения и встроенные объекты

Ссылки, изображения и встроенные объекты — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-links-media"></a>
## Ссылки, изображения и встроенные объекты

HTML-ссылки и встроенные объекты имеют специализированные свойства: адреса, размеры и параметры размещения. Эти методы меняют DOM-представление элемента; загрузка ресурса выполняется окружающим приложением.

### Ссылки и области перехода

- `document\dom\dom_html_anchor_element_blur`
- `document\dom\dom_html_anchor_element_focus`
- `document\dom\dom_html_anchor_element_get_access_key`
- `document\dom\dom_html_anchor_element_get_charset`
- `document\dom\dom_html_anchor_element_get_coords`
- `document\dom\dom_html_anchor_element_get_href`
- `document\dom\dom_html_anchor_element_get_hreflang`
- `document\dom\dom_html_anchor_element_get_name`
- `document\dom\dom_html_anchor_element_get_rel`
- `document\dom\dom_html_anchor_element_get_rev`
- `document\dom\dom_html_anchor_element_get_shape`
- `document\dom\dom_html_anchor_element_get_tab_index`
- `document\dom\dom_html_anchor_element_get_target`
- `document\dom\dom_html_anchor_element_get_type`
- `document\dom\dom_html_anchor_element_set_access_key`
- `document\dom\dom_html_anchor_element_set_charset`
- `document\dom\dom_html_anchor_element_set_coords`
- `document\dom\dom_html_anchor_element_set_href`
- `document\dom\dom_html_anchor_element_set_hreflang`
- `document\dom\dom_html_anchor_element_set_name`
- `document\dom\dom_html_anchor_element_set_rel`
- `document\dom\dom_html_anchor_element_set_rev`
- `document\dom\dom_html_anchor_element_set_shape`
- `document\dom\dom_html_anchor_element_set_tab_index`
- `document\dom\dom_html_anchor_element_set_target`
- `document\dom\dom_html_anchor_element_set_type`
- `document\dom\dom_html_area_element_get_access_key`
- `document\dom\dom_html_area_element_get_alt`
- `document\dom\dom_html_area_element_get_coords`
- `document\dom\dom_html_area_element_get_href`
- `document\dom\dom_html_area_element_get_no_href`
- `document\dom\dom_html_area_element_get_shape`
- `document\dom\dom_html_area_element_get_tab_index`
- `document\dom\dom_html_area_element_get_target`
- `document\dom\dom_html_area_element_set_access_key`
- `document\dom\dom_html_area_element_set_alt`
- `document\dom\dom_html_area_element_set_coords`
- `document\dom\dom_html_area_element_set_href`
- `document\dom\dom_html_area_element_set_no_href`
- `document\dom\dom_html_area_element_set_shape`
- `document\dom\dom_html_area_element_set_tab_index`
- `document\dom\dom_html_area_element_set_target`
- `document\dom\dom_html_link_element_get_charset`
- `document\dom\dom_html_link_element_get_disabled`
- `document\dom\dom_html_link_element_get_href`
- `document\dom\dom_html_link_element_get_hreflang`
- `document\dom\dom_html_link_element_get_media`
- `document\dom\dom_html_link_element_get_rel`
- `document\dom\dom_html_link_element_get_rev`
- `document\dom\dom_html_link_element_get_target`
- `document\dom\dom_html_link_element_get_type`
- `document\dom\dom_html_link_element_set_charset`
- `document\dom\dom_html_link_element_set_disabled`
- `document\dom\dom_html_link_element_set_href`
- `document\dom\dom_html_link_element_set_hreflang`
- `document\dom\dom_html_link_element_set_media`
- `document\dom\dom_html_link_element_set_rel`
- `document\dom\dom_html_link_element_set_rev`
- `document\dom\dom_html_link_element_set_target`
- `document\dom\dom_html_link_element_set_type`

### Изображения и карты ссылок

- `document\dom\dom_html_image_element_get_align`
- `document\dom\dom_html_image_element_get_alt`
- `document\dom\dom_html_image_element_get_border`
- `document\dom\dom_html_image_element_get_height`
- `document\dom\dom_html_image_element_get_hspace`
- `document\dom\dom_html_image_element_get_is_map`
- `document\dom\dom_html_image_element_get_long_desc`
- `document\dom\dom_html_image_element_get_name`
- `document\dom\dom_html_image_element_get_src`
- `document\dom\dom_html_image_element_get_use_map`
- `document\dom\dom_html_image_element_get_vspace`
- `document\dom\dom_html_image_element_get_width`
- `document\dom\dom_html_image_element_set_align`
- `document\dom\dom_html_image_element_set_alt`
- `document\dom\dom_html_image_element_set_border`
- `document\dom\dom_html_image_element_set_height`
- `document\dom\dom_html_image_element_set_hspace`
- `document\dom\dom_html_image_element_set_is_map`
- `document\dom\dom_html_image_element_set_long_desc`
- `document\dom\dom_html_image_element_set_name`
- `document\dom\dom_html_image_element_set_src`
- `document\dom\dom_html_image_element_set_use_map`
- `document\dom\dom_html_image_element_set_vspace`
- `document\dom\dom_html_image_element_set_width`
- `document\dom\dom_html_map_element_get_areas`
- `document\dom\dom_html_map_element_get_name`
- `document\dom\dom_html_map_element_set_name`

### Фреймы

- `document\dom\dom_html_frame_element_get_content_document`
- `document\dom\dom_html_frame_element_get_frame_border`
- `document\dom\dom_html_frame_element_get_long_desc`
- `document\dom\dom_html_frame_element_get_margin_height`
- `document\dom\dom_html_frame_element_get_margin_width`
- `document\dom\dom_html_frame_element_get_name`
- `document\dom\dom_html_frame_element_get_no_resize`
- `document\dom\dom_html_frame_element_get_scrolling`
- `document\dom\dom_html_frame_element_get_src`
- `document\dom\dom_html_frame_element_set_frame_border`
- `document\dom\dom_html_frame_element_set_long_desc`
- `document\dom\dom_html_frame_element_set_margin_height`
- `document\dom\dom_html_frame_element_set_margin_width`
- `document\dom\dom_html_frame_element_set_name`
- `document\dom\dom_html_frame_element_set_no_resize`
- `document\dom\dom_html_frame_element_set_scrolling`
- `document\dom\dom_html_frame_element_set_src`
- `document\dom\dom_html_frame_set_element_get_cols`
- `document\dom\dom_html_frame_set_element_get_rows`
- `document\dom\dom_html_frame_set_element_set_cols`
- `document\dom\dom_html_frame_set_element_set_rows`
- `document\dom\dom_html_iframe_element_get_align`
- `document\dom\dom_html_iframe_element_get_content_document`
- `document\dom\dom_html_iframe_element_get_frame_border`
- `document\dom\dom_html_iframe_element_get_height`
- `document\dom\dom_html_iframe_element_get_long_desc`
- `document\dom\dom_html_iframe_element_get_margin_height`
- `document\dom\dom_html_iframe_element_get_margin_width`
- `document\dom\dom_html_iframe_element_get_name`
- `document\dom\dom_html_iframe_element_get_scrolling`
- `document\dom\dom_html_iframe_element_get_src`
- `document\dom\dom_html_iframe_element_get_width`
- `document\dom\dom_html_iframe_element_set_align`
- `document\dom\dom_html_iframe_element_set_frame_border`
- `document\dom\dom_html_iframe_element_set_height`
- `document\dom\dom_html_iframe_element_set_long_desc`
- `document\dom\dom_html_iframe_element_set_margin_height`
- `document\dom\dom_html_iframe_element_set_margin_width`
- `document\dom\dom_html_iframe_element_set_name`
- `document\dom\dom_html_iframe_element_set_scrolling`
- `document\dom\dom_html_iframe_element_set_src`
- `document\dom\dom_html_iframe_element_set_width`

### Встроенные объекты и параметры

- `document\dom\dom_html_applet_element_get_align`
- `document\dom\dom_html_applet_element_get_alt`
- `document\dom\dom_html_applet_element_get_archive`
- `document\dom\dom_html_applet_element_get_code`
- `document\dom\dom_html_applet_element_get_code_base`
- `document\dom\dom_html_applet_element_get_height`
- `document\dom\dom_html_applet_element_get_hspace`
- `document\dom\dom_html_applet_element_get_name`
- `document\dom\dom_html_applet_element_get_object`
- `document\dom\dom_html_applet_element_get_vspace`
- `document\dom\dom_html_applet_element_get_width`
- `document\dom\dom_html_applet_element_set_align`
- `document\dom\dom_html_applet_element_set_alt`
- `document\dom\dom_html_applet_element_set_archive`
- `document\dom\dom_html_applet_element_set_code`
- `document\dom\dom_html_applet_element_set_code_base`
- `document\dom\dom_html_applet_element_set_height`
- `document\dom\dom_html_applet_element_set_hspace`
- `document\dom\dom_html_applet_element_set_name`
- `document\dom\dom_html_applet_element_set_object`
- `document\dom\dom_html_applet_element_set_vspace`
- `document\dom\dom_html_applet_element_set_width`
- `document\dom\dom_html_document_get_anchors`
- `document\dom\dom_html_document_get_applets`
- `document\dom\dom_html_document_get_images`
- `document\dom\dom_html_object_element_get_align`
- `document\dom\dom_html_object_element_get_archive`
- `document\dom\dom_html_object_element_get_border`
- `document\dom\dom_html_object_element_get_code`
- `document\dom\dom_html_object_element_get_code_base`
- `document\dom\dom_html_object_element_get_code_type`
- `document\dom\dom_html_object_element_get_content_document`
- `document\dom\dom_html_object_element_get_data`
- `document\dom\dom_html_object_element_get_declare`
- `document\dom\dom_html_object_element_get_height`
- `document\dom\dom_html_object_element_get_hspace`
- `document\dom\dom_html_object_element_get_name`
- `document\dom\dom_html_object_element_get_standby`
- `document\dom\dom_html_object_element_get_tab_index`
- `document\dom\dom_html_object_element_get_type`
- `document\dom\dom_html_object_element_get_use_map`
- `document\dom\dom_html_object_element_get_vspace`
- `document\dom\dom_html_object_element_get_width`
- `document\dom\dom_html_object_element_set_align`
- `document\dom\dom_html_object_element_set_archive`
- `document\dom\dom_html_object_element_set_border`
- `document\dom\dom_html_object_element_set_code`
- `document\dom\dom_html_object_element_set_code_base`
- `document\dom\dom_html_object_element_set_code_type`
- `document\dom\dom_html_object_element_set_data`
- `document\dom\dom_html_object_element_set_declare`
- `document\dom\dom_html_object_element_set_height`
- `document\dom\dom_html_object_element_set_hspace`
- `document\dom\dom_html_object_element_set_name`
- `document\dom\dom_html_object_element_set_standby`
- `document\dom\dom_html_object_element_set_tab_index`
- `document\dom\dom_html_object_element_set_type`
- `document\dom\dom_html_object_element_set_use_map`
- `document\dom\dom_html_object_element_set_vspace`
- `document\dom\dom_html_object_element_set_width`
- `document\dom\dom_html_param_element_get_name`
- `document\dom\dom_html_param_element_get_type`
- `document\dom\dom_html_param_element_get_value`
- `document\dom\dom_html_param_element_get_value_type`
- `document\dom\dom_html_param_element_set_name`
- `document\dom\dom_html_param_element_set_type`
- `document\dom\dom_html_param_element_set_value`
- `document\dom\dom_html_param_element_set_value_type`

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
