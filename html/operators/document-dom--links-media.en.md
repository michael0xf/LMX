# Links, images and embedded objects

Links, images and embedded objects — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L24447) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L33524)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_blur(ele := input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_899d4ab586609ca0).

- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L33531)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_focus(ele := input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_747f18fe5a8e37c3).

- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L26759)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_access_key(anchor := input_anchor; access_key := input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c45c5ffdbfbd5c3).

- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L26770)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_charset(anchor := input_anchor; charset := input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4f1462c341834bd).

- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L26781)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_coords(anchor := input_anchor; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_355d77c67ba554e9).

- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L26792)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_href(anchor := input_anchor; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5459aca86bea2ad).

- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26803)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_hreflang(anchor := input_anchor; hreflang := input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8fb38519187c830).

- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L26814)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_name(anchor := input_anchor; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f9d651d32e5c2ff3).

- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L26825)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rel(anchor := input_anchor; rel := input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1a2c6b1c8d41201).

- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L26836)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rev(anchor := input_anchor; rev := input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa9f4a74b0488dd0).

- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L26847)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_shape(anchor := input_anchor; shape := input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b89147f3a5392be).

- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L26747)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_tab_index(anchor := input_anchor; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0eb7a4ce7d8640eb).

- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L26858)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_target(anchor := input_anchor; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd0115015592ee57).

- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L26869)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_type(anchor := input_anchor; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b2bc7b3ae7efa669).

- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L26625)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_access_key(anchor := input_anchor; access_key := input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_277659759e5e58ca).

- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L26636)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_charset(anchor := input_anchor; charset := input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12a9a37f24897d22).

- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L26647)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_coords(anchor := input_anchor; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_459926aefd8fd8f8).

- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L26658)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_href(anchor := input_anchor; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a541bb40c3b0806a).

- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26669)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_hreflang(anchor := input_anchor; hreflang := input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1686f7517785dcae).

- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26680)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_name(anchor := input_anchor; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28b9cc11300b2b2f).

- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L26691)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rel(anchor := input_anchor; rel := input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb1031319d69cb53).

- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L26702)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rev(anchor := input_anchor; rev := input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_345bf7461453cf5d).

- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L26713)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_shape(anchor := input_anchor; shape := input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1957f6786cf5ce22).

- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L26613)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_tab_index(anchor := input_anchor; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4ec0da3f1e2196a2).

- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L26724)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_target(anchor := input_anchor; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c2440feae9c2cfa).

- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L26735)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_type(anchor := input_anchor; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fec46ff5595e952e).

- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27250)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_access_key(area := input_area; access_key := input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_525c3b81f1460a7a).

- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27261)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_alt(area := input_area; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e254de453bfd0fc4).

- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27272)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_coords(area := input_area; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c3c2bd8055644647).

- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27283)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_href(area := input_area; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e90d15f423aed1a3).

- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L27157)

  Get the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_no_href(ele := input_ele; no_href := input_no_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_68a6dc2cd760a53b).

- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27294)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_shape(area := input_area; shape := input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7fabd8da10472cc).

- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27238)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_tab_index(area := input_area; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_769a1e7e35b3fcea).

- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27305)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_target(area := input_area; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_145165345fde7088).

- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27169)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_access_key(area := input_area; access_key := input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d8f79ee46a59a07).

- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27180)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_alt(area := input_area; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_65cc76a2bd0be029).

- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27191)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_coords(area := input_area; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_10e8b9baecd7fbe0).

- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27202)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_href(area := input_area; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e7b31164993952b).

- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L27129)

  Set the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_no_href(ele := input_ele; no_href := input_no_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_757fb3bdfb587d7f).

- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27213)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_shape(area := input_area; shape := input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6f4603bf387b11d).

- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27143)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_tab_index(area := input_area; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9623214bc527cb72).

- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27224)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_target(area := input_area; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e3504ee22a92d6).

- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L29901)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_charset(ele := input_ele; charset := input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ceb51e58f3a0c9b8).

- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29800)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_disabled(ele := input_ele; disabled := input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7da1ed8c9cd5c8e6).

- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L29912)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_href(ele := input_ele; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a5d5be5f32e7f01).

- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L29923)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_hreflang(ele := input_ele; hreflang := input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52919d4f14701941).

- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L29934)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_media(ele := input_ele; media := input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aefe105bb496c3de).

- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L29945)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rel(ele := input_ele; rel := input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f480c82c7595279).

- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L29956)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rev(ele := input_ele; rev := input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_75dbc5adb35feaef).

- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29967)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_target(ele := input_ele; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7125f17f4940eab).

- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29978)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_type(ele := input_ele; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a1ce7a8f921027d).

- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L29812)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_charset(ele := input_ele; charset := input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_abf16f58a7222a2f).

- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29786)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_disabled(ele := input_ele; disabled := input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a255db1e79acb2).

- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L29823)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_href(ele := input_ele; href := input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a94e49a11de336).

- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L29834)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_hreflang(ele := input_ele; hreflang := input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ad213cb6e9453a).

- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L29845)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_media(ele := input_ele; media := input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1cd2519116c12fe).

- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L29856)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rel(ele := input_ele; rel := input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9eb0e54bab615c21).

- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L29867)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rev(ele := input_ele; rev := input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a32e0766f7960cad).

- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29878)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_target(ele := input_ele; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23b282b9bf008455).

- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L29889)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_type(ele := input_ele; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_244a6647ebe9ec62).

### Images and image maps

| Arguments | Meaning and use |
| --- | --- |
| `image`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `src`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `alt`, `long_desc`, `areas` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29095)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_align(image := input_image; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e59ab68e8ad3d79).

- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29106)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_alt(image := input_image; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_270ae065e89b3a5f).

- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L29117)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_border(image := input_image; border := input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d67268888aa1406d).

- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29050)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_height(image := input_image; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5dbd08a5802f8f0).

- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L29061)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_hspace(image := input_image; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70628f97947afbf0).

- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L28960)

  Get the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_is_map(ele := input_ele; is_map := input_is_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6bfc9964ffe6aa22).

- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29128)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_long_desc(image := input_image; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6a9bfbc1f91a6289).

- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29139)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_name(image := input_image; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bcc6c8a1584e411).

- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29150)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_src(image := input_image; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fbd190f9ffd8440).

- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29161)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_use_map(image := input_image; use_map := input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2356923ddb028de1).

- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L29072)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_vspace(image := input_image; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_657f2fa93ffc765c).

- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29083)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_width(image := input_image; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3b29c50e550657ae).

- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28972)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_align(image := input_image; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e829e32044e877d7).

- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28983)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_alt(image := input_image; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_873a69dfdc8a3147).

- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L28994)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_border(image := input_image; border := input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c35775acd8e41df).

- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28913)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_height(image := input_image; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6271f66bb712f65f).

- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28924)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_hspace(image := input_image; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f17c7e3146e84d0).

- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L28901)

  Set the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_is_map(ele := input_ele; is_map := input_is_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49c47008ed6c8ad9).

- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29005)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_long_desc(image := input_image; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44fe7d51fb490555).

- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29016)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_name(image := input_image; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52d897eb37042889).

- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29027)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_src(image := input_image; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c360c6e7ccb9466).

- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29038)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_use_map(image := input_image; use_map := input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ba920c62b60384cb).

- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28935)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_vspace(image := input_image; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9fac7d69d80931e).

- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28946)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_width(image := input_image; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf01553d280e449b).

- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L30004)

  Get the areas property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_areas(ele := input_ele; areas := input_areas)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d0798b1968b3f98f).

- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30016)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_name(ele := input_ele; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6af88a98190ca9c8).

- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29990)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_map_element_set_name(ele := input_ele; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cea96c66c5894016).

### Frames

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `src`, `name` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `long_desc`, `no_resize`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28407)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_content_document(ele := input_ele; content_document := input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95730103e6e00902).

- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28430)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_frame_border(element := input_element; frame_border := input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9531d9e1230ee56f).

- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28419)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1450ffecbc2dadf2).

- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28441)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_height(element := input_element; margin_height := input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4b79445e6feb6b7).

- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28452)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_width(element := input_element; margin_width := input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b2558f25b1e4077).

- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28463)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cab28fb174e148d6).

- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28317)

  Get the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_no_resize(ele := input_ele; no_resize := input_no_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24cebd5d3228323e).

- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28474)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_scrolling(element := input_element; scrolling := input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f78c74dc371f36d4).

- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28485)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_src(element := input_element; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7672d615ad4cd300).

- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28340)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_frame_border(element := input_element; frame_border := input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72886db98b1e9540).

- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28329)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5050c28d6db130b).

- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28351)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_height(element := input_element; margin_height := input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5deb98598541e078).

- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28362)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_width(element := input_element; margin_width := input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4d6d1af58a17167).

- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28373)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0de56843edd022b).

- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28303)

  Set the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_no_resize(ele := input_ele; no_resize := input_no_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7125bfbb82eca3ff).

- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28384)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_scrolling(element := input_element; scrolling := input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9392a28ee25c092a).

- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28395)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_src(element := input_element; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1c353ac0edb6c9c).

- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L28520)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_cols(ele := input_ele; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60dbdcf2520fa3b3).

- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L28531)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_rows(element := input_element; rows := input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11dbe57f0d2cd84b).

- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L28497)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_cols(ele := input_ele; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50adab5fbbfd110c).

- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L28508)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_rows(element := input_element; rows := input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9545585bb9ffce9a).

- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28799)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_align(element := input_element; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50cee3c4d4c2950b).

- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28776)

  Get the content_document property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_content_document(ele := input_ele; content_document := input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d2dc7bfb2ea65d).

- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28810)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_frame_border(element := input_element; frame_border := input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93d4605cb708bae3).

- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28821)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_height(element := input_element; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1447aa2fc6f5762b).

- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28788)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_810188a857e656bb).

- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28832)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_height(element := input_element; margin_height := input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bd33570d632c5bb7).

- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28843)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_width(element := input_element; margin_width := input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4ad5a8355bccb5f).

- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28854)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb5a418e38a6c4dc).

- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28865)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_scrolling(element := input_element; scrolling := input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88e8cb1cd59e35c6).

- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28876)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_src(element := input_element; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_048b0649a5b819b4).

- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28887)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_width(element := input_element; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c05700b3c33bb5db).

- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28674)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_align(element := input_element; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a6359f6226d10801).

- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28685)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_frame_border(element := input_element; frame_border := input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1feda9872e30cb5).

- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28696)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_height(element := input_element; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28f2d2b90243a398).

- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28663)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fe3c955b486c20e4).

- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28707)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_height(element := input_element; margin_height := input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5b74775b0491fe4).

- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28718)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_width(element := input_element; margin_width := input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64a5e0daeb352054).

- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28729)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_87781663236e25e8).

- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28740)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_scrolling(element := input_element; scrolling := input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3c3201529f8a0d5).

- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28751)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_src(element := input_element; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70ef1e8a7c10e6b0).

- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28762)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_width(element := input_element; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_027d2b6b63600135).

### Embedded objects and parameters

| Arguments | Meaning and use |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name`, `value`, `data` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `col`, `alt`, `tab_index`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27027)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_align(applet := input_applet; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e95fbe12f3290871).

- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27038)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_alt(applet := input_applet; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4277c81cb894bd6).

- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L27049)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_archive(applet := input_applet; archive := input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc25afaabdd380c9).

- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L27071)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code(applet := input_applet; code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26ec02615962639b).

- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L27060)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code_base(applet := input_applet; code_base := input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a583943cfc63ab5).

- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27082)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_height(applet := input_applet; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48f040743750322d).

- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L27004)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_hspace(applet := input_applet; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_585c9fdc5a49fa5b).

- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27093)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_name(applet := input_applet; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8614e609e670469f).

- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L27104)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_object(applet := input_applet; object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0bb63b174e980f5).

- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L27015)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_vspace(applet := input_applet; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67cb26c0d6c2de64).

- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27115)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_width(applet := input_applet; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1ad37c830d5739a).

- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L26904)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_align(applet := input_applet; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8e447bcad59c5c8).

- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L26915)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_alt(applet := input_applet; alt := input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e83b2d16d33e357a).

- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L26926)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_archive(applet := input_applet; archive := input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_201b8602c517d595).

- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L26948)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code(applet := input_applet; code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c87a0c604cf82a3).

- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L26937)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code_base(applet := input_applet; code_base := input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a14110a672df7ca7).

- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L26959)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_height(applet := input_applet; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b1bbf46a58e38d2).

- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L26881)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_hspace(applet := input_applet; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e549f659607dadfc).

- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26970)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_name(applet := input_applet; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c302ac4cb9e1a77b).

- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L26981)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_object(applet := input_applet; object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d448f128c2005fc).

- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L26892)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_vspace(applet := input_applet; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7b45e36b30f1d71).

- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L26992)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_width(applet := input_applet; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_033e9387b1a93a81).

- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L27909)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_document_get_anchors(doc := input_doc; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d78ec3df0e4ddb0).

- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L27915)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_document_get_applets(doc := input_doc; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b86a4433545359bb).

- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L27927)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_document_get_images(doc := input_doc; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d54578bfff6911d).

- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30452)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_align(object := input_object; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2842094c11291b9).

- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L30463)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_archive(object := input_object; archive := input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13be4bffc367081e).

- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30474)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_border(object := input_object; border := input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_398c693a057404de).

- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L30496)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code(object := input_object; code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55ede9614fdf5094).

- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L30485)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_base(object := input_object; code_base := input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16950719823a6fa2).

- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L30507)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_type(object := input_object; code_type := input_code_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17f4bd675617e476).

- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30428)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_content_document(object := input_object; content_document := input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2be378bc177468d9).

- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L30518)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_data(object := input_object; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0407533a87107d31).

- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L30238)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_declare(ele := input_ele; declare := input_declare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5c8ddff79c1b447).

- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30529)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_height(object := input_object; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a60761464e4e066).

- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30394)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_hspace(object := input_object; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cfe511fbca34bd21).

- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30540)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_name(object := input_object; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f512721edaa8532e).

- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L30551)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_standby(object := input_object; standby := input_standby)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c2c26b4e5336b81).

- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30405)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_tab_index(object := input_object; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d49732ad2012a1c5).

- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30562)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_type(object := input_object; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_259e17b97aa8432f).

- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30573)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_use_map(object := input_object; use_map := input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd53723288836a62).

- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30416)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_vspace(object := input_object; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_545d02f402d0fe8f).

- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30584)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_width(object := input_object; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_320991ecd1590978).

- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30250)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_align(object := input_object; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_da5db566effda1d8).

- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L30261)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_archive(object := input_object; archive := input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4fb71d98ea3ce46).

- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30272)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_border(object := input_object; border := input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92469c796b6ff96d).

- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L30294)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code(object := input_object; code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7215c826d99e40b).

- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L30283)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_base(object := input_object; code_base := input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47f2b12cf3e0f2c4).

- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L30305)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_type(object := input_object; code_type := input_code_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8254ee7065b1c4ce).

- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L30316)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_data(object := input_object; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e40494dda87b8690).

- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L30192)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_declare(ele := input_ele; declare := input_declare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_977989ab3a244f45).

- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30327)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_height(object := input_object; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d66c1efe398f7950).

- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30204)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_hspace(object := input_object; hspace := input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d43ed3cfdb9b044).

- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30338)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_name(object := input_object; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff4b325b906e02b8).

- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L30349)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_standby(object := input_object; standby := input_standby)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f72ad3ccabdab38).

- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30215)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_tab_index(object := input_object; tab_index := input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46c8aed4972cfabc).

- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30360)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_type(object := input_object; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_130cc9f7adec57be).

- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30371)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_use_map(object := input_object; use_map := input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6cdd4867e13fad46).

- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30226)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_vspace(object := input_object; vspace := input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e894325f432c4106).

- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30382)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_width(object := input_object; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_083c827596cc8a08).

- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31049)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_686bb1682e00f2a2).

- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31060)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_type(element := input_element; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5e9f4f3c793d490).

- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31027)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value(ele := input_ele; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff15db6b376d8f6f).

- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L31038)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value_type(ele := input_ele; value_type := input_value_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7bd58ba8e5fd4af).

- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31015)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_name(element := input_element; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1fa0071ee2ee6958).

- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30982)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_type(ele := input_ele; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4a15f00f5a709c0).

- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30993)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value(ele := input_ele; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d0c4450e4a2e349).

- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L31004)

  **Call shape:**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value_type(ele := input_ele; value_type := input_value_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_248a8758a30142cf).

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
