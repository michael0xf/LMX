# Links, images and embedded objects

Links, images and embedded objects — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L35255) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-links-media"></a>
## Links, images and embedded objects

HTML links and embedded objects expose specialized properties such as addresses, dimensions and placement. These methods modify the DOM element representation; the surrounding application loads resources.

### Links and link areas

| Arguments | Meaning and use |
| --- | --- |
| `anchor`, `ele`, `area` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `href`, `target`, `rel`, `rev`, `hreflang`, `type`, `charset`, `name` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `coords`, `shape` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `tab_index`, `access_key`, `alt`, `disabled`, `no_href` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L50228)
- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L50229)
- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50230)
- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L50231)
- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L50232)
- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L50233)
- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L50234)
- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50235)
- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L50236)
- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L50237)
- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L50238)
- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50239)
- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L50240)
- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50241)
- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50242)
- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L50243)
- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L50244)
- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L50245)
- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L50246)
- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50247)
- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L50248)
- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L50249)
- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L50250)
- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50251)
- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L50252)
- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50253)
- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50276)
- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L50277)
- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L50278)
- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L50279)
- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L50280)
- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L50281)
- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50282)
- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L50283)
- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50284)
- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L50285)
- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L50286)
- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L50287)
- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L50288)
- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L50289)
- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50290)
- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L50291)
- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L50529)
- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50530)
- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L50531)
- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L50532)
- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L50533)
- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L50534)
- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L50535)
- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L50536)
- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50537)
- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L50538)
- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50539)
- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L50540)
- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L50541)
- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L50542)
- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L50543)
- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L50544)
- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L50545)
- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50546)

### Images and image maps

| Arguments | Meaning and use |
| --- | --- |
| `image`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `src`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `alt`, `long_desc`, `areas` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50450)
- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L50451)
- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L50452)
- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50453)
- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L50454)
- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L50455)
- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50456)
- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50457)
- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L50458)
- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L50459)
- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L50460)
- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50461)
- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50462)
- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L50463)
- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L50464)
- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50465)
- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L50466)
- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L50467)
- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50468)
- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50469)
- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L50470)
- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L50471)
- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L50472)
- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50473)
- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L50547)
- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50548)
- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50549)

### Frames

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `src`, `name` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `long_desc`, `no_resize`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L50394)
- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L50395)
- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50396)
- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L50397)
- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L50398)
- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50399)
- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L50400)
- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L50401)
- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L50402)
- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L50403)
- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50404)
- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L50405)
- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L50406)
- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50407)
- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L50408)
- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L50409)
- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L50410)
- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L50411)
- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L50412)
- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L50413)
- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L50414)
- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50429)
- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L50430)
- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L50431)
- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50432)
- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50433)
- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L50434)
- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L50435)
- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50436)
- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L50437)
- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L50438)
- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50439)
- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50440)
- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L50441)
- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50442)
- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L50443)
- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L50444)
- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L50445)
- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50446)
- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L50447)
- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L50448)
- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50449)

### Embedded objects and parameters

| Arguments | Meaning and use |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name`, `value`, `data` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `col`, `alt`, `tab_index`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50254)
- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L50255)
- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L50256)
- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L50257)
- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L50258)
- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50259)
- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L50260)
- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50261)
- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L50262)
- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L50263)
- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50264)
- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50265)
- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L50266)
- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L50267)
- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L50268)
- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L50269)
- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50270)
- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L50271)
- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50272)
- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L50273)
- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L50274)
- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50275)
- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L50344)
- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L50345)
- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L50351)
- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50564)
- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L50565)
- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L50566)
- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L50567)
- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L50568)
- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L50569)
- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L50570)
- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L50571)
- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L50572)
- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50574)
- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L50575)
- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50576)
- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L50577)
- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50578)
- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50579)
- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L50580)
- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L50581)
- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50582)
- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50583)
- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L50584)
- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L50585)
- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L50586)
- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L50587)
- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L50588)
- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L50589)
- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L50590)
- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50591)
- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L50592)
- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50593)
- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L50594)
- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50595)
- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50596)
- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L50597)
- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L50598)
- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50599)
- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50632)
- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50633)
- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50634)
- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L50635)
- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50636)
- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50637)
- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50638)
- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L50639)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
