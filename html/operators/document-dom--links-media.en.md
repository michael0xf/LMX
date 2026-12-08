# Links, images and embedded objects

Links, images and embedded objects — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26473) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36483)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36483):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-221)

  Source: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_899d4ab586609ca0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36490)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36490):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-241)

  Source: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_747f18fe5a8e37c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27918)

  **Call shape [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27918):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c45c5ffdbfbd5c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27929)

  **Call shape [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27929):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4f1462c341834bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27940)

  **Call shape [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27940):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_355d77c67ba554e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27951)

  **Call shape [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27951):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5459aca86bea2ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27962)

  **Call shape [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27962):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8fb38519187c830).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27973)

  **Call shape [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27973):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f9d651d32e5c2ff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27984)

  **Call shape [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27984):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1a2c6b1c8d41201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27995)

  **Call shape [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27995):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa9f4a74b0488dd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28006)

  **Call shape [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28006):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b89147f3a5392be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27906)

  **Call shape [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27906):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-200)

  Source: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0eb7a4ce7d8640eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28017)

  **Call shape [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28017):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd0115015592ee57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28028)

  **Call shape [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28028):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b2bc7b3ae7efa669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27784)

  **Call shape [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27784):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_277659759e5e58ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27795)

  **Call shape [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L27795):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12a9a37f24897d22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27806)

  **Call shape [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27806):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_459926aefd8fd8f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27817)

  **Call shape [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27817):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a541bb40c3b0806a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27828)

  **Call shape [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27828):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1686f7517785dcae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27839)

  **Call shape [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27839):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28b9cc11300b2b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27850)

  **Call shape [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L27850):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb1031319d69cb53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27861)

  **Call shape [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L27861):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_345bf7461453cf5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27872)

  **Call shape [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27872):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1957f6786cf5ce22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28040)

  **Call shape [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28040):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-207)

  Source: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4ec0da3f1e2196a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27883)

  **Call shape [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27883):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c2440feae9c2cfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27894)

  **Call shape [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27894):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fec46ff5595e952e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28407)

  **Call shape [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28407):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_525c3b81f1460a7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28418)

  **Call shape [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28418):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e254de453bfd0fc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28429)

  **Call shape [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28429):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c3c2bd8055644647).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28440)

  **Call shape [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28440):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e90d15f423aed1a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28395)

  Get the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L28395):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-94)

  Source: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_68a6dc2cd760a53b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28451)

  **Call shape [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28451):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7fabd8da10472cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28381)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28381):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-122)

  Source: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_769a1e7e35b3fcea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28462)

  **Call shape [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28462):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_145165345fde7088).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28312)

  **Call shape [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28312):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d8f79ee46a59a07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28323)

  **Call shape [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28323):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_65cc76a2bd0be029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28334)

  **Call shape [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28334):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_10e8b9baecd7fbe0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28345)

  **Call shape [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28345):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e7b31164993952b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28300)

  Set the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L28300):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-108)

  Source: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_757fb3bdfb587d7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28356)

  **Call shape [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28356):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6f4603bf387b11d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28476)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28476):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-136)

  Source: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9623214bc527cb72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28367)

  **Call shape [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28367):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e3504ee22a92d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31073)

  **Call shape [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31073):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ceb51e58f3a0c9b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31061)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31061):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-95)

  Source: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7da1ed8c9cd5c8e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31084)

  **Call shape [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31084):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a5d5be5f32e7f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31095)

  **Call shape [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31095):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52919d4f14701941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31106)

  **Call shape [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31106):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aefe105bb496c3de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31117)

  **Call shape [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31117):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f480c82c7595279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31128)

  **Call shape [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31128):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_75dbc5adb35feaef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31139)

  **Call shape [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31139):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7125f17f4940eab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31150)

  **Call shape [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31150):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a1ce7a8f921027d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30970)

  **Call shape [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30970):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_abf16f58a7222a2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30958)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30958):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-109)

  Source: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a255db1e79acb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30981)

  **Call shape [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30981):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a94e49a11de336).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30992)

  **Call shape [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30992):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ad213cb6e9453a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31003)

  **Call shape [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31003):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1cd2519116c12fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31014)

  **Call shape [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31014):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9eb0e54bab615c21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31025)

  **Call shape [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31025):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a32e0766f7960cad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31036)

  **Call shape [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31036):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23b282b9bf008455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31047)

  **Call shape [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31047):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_244a6647ebe9ec62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Images and image maps

| Arguments | Meaning and use |
| --- | --- |
| `image`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `src`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `alt`, `long_desc`, `areas` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30267)

  **Call shape [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30267):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e59ab68e8ad3d79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30278)

  **Call shape [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30278):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_270ae065e89b3a5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30289)

  **Call shape [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30289):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d67268888aa1406d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30208)

  **Call shape [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30208):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-196)

  Source: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5dbd08a5802f8f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30219)

  **Call shape [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30219):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-210)

  Source: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70628f97947afbf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30255)

  Get the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L30255):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-259)

  Source: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6bfc9964ffe6aa22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30300)

  **Call shape [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30300):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6a9bfbc1f91a6289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30311)

  **Call shape [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30311):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bcc6c8a1584e411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30322)

  **Call shape [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30322):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fbd190f9ffd8440).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30333)

  **Call shape [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30333):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2356923ddb028de1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30230)

  **Call shape [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30230):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-224)

  Source: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_657f2fa93ffc765c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30241)

  **Call shape [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30241):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-238)

  Source: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3b29c50e550657ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30130)

  **Call shape [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30130):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e829e32044e877d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30141)

  **Call shape [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30141):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_873a69dfdc8a3147).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30152)

  **Call shape [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30152):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c35775acd8e41df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Call shape [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-203)

  Source: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6271f66bb712f65f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30082)

  **Call shape [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30082):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-217)

  Source: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f17c7e3146e84d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30118)

  Set the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30118):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-273)

  Source: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49c47008ed6c8ad9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30163)

  **Call shape [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30163):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44fe7d51fb490555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30174)

  **Call shape [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30174):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52d897eb37042889).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30185)

  **Call shape [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30185):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c360c6e7ccb9466).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30196)

  **Call shape [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30196):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ba920c62b60384cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30093)

  **Call shape [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30093):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-231)

  Source: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9fac7d69d80931e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30104)

  **Call shape [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30104):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-245)

  Source: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf01553d280e449b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31176)

  Get the areas property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31176):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-213)

  Source: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d0798b1968b3f98f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31188)

  **Call shape [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31188):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-153)

  Source: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6af88a98190ca9c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31162)

  **Call shape [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31162):**

  ```lm2
  document\dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-170)

  Source: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cea96c66c5894016).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Frames

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `src`, `name` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `long_desc`, `no_resize`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29579)

  **Call shape [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29579):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-223)

  Source: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95730103e6e00902).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29602)

  **Call shape [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29602):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9531d9e1230ee56f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29591)

  **Call shape [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29591):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1450ffecbc2dadf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29613)

  **Call shape [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29613):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4b79445e6feb6b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29624)

  **Call shape [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29624):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b2558f25b1e4077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29635)

  **Call shape [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29635):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cab28fb174e148d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29566)

  Get the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29566):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-94)

  Source: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24cebd5d3228323e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29646)

  **Call shape [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29646):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f78c74dc371f36d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29657)

  **Call shape [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29657):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7672d615ad4cd300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29497)

  **Call shape [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29497):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72886db98b1e9540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29486)

  **Call shape [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29486):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5050c28d6db130b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29508)

  **Call shape [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29508):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5deb98598541e078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29519)

  **Call shape [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29519):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4d6d1af58a17167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29530)

  **Call shape [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29530):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0de56843edd022b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29474)

  Set the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L29474):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-108)

  Source: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7125bfbb82eca3ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29541)

  **Call shape [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29541):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9392a28ee25c092a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29552)

  **Call shape [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29552):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1c353ac0edb6c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29692)

  **Call shape [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L29692):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60dbdcf2520fa3b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29703)

  **Call shape [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L29703):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11dbe57f0d2cd84b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29669)

  **Call shape [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L29669):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50adab5fbbfd110c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29680)

  **Call shape [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L29680):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9545585bb9ffce9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29971)

  **Call shape [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29971):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50cee3c4d4c2950b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29948)

  Get the content_document property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29948):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-206)

  Source: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d2dc7bfb2ea65d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29982)

  **Call shape [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29982):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93d4605cb708bae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29993)

  **Call shape [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29993):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1447aa2fc6f5762b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29960)

  **Call shape [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29960):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_810188a857e656bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30004)

  **Call shape [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30004):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bd33570d632c5bb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30015)

  **Call shape [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30015):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4ad5a8355bccb5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30026)

  **Call shape [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30026):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb5a418e38a6c4dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30037)

  **Call shape [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30037):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88e8cb1cd59e35c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30048)

  **Call shape [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30048):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_048b0649a5b819b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30059)

  **Call shape [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30059):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c05700b3c33bb5db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29846)

  **Call shape [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29846):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a6359f6226d10801).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29857)

  **Call shape [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29857):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1feda9872e30cb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29868)

  **Call shape [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29868):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28f2d2b90243a398).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29835)

  **Call shape [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29835):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fe3c955b486c20e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29879)

  **Call shape [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29879):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5b74775b0491fe4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29890)

  **Call shape [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29890):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64a5e0daeb352054).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29901)

  **Call shape [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29901):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_87781663236e25e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29912)

  **Call shape [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29912):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3c3201529f8a0d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29923)

  **Call shape [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29923):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70ef1e8a7c10e6b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29934)

  **Call shape [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29934):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_027d2b6b63600135).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Embedded objects and parameters

| Arguments | Meaning and use |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name`, `value`, `data` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `col`, `alt`, `tab_index`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175)

  **Call shape [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e95fbe12f3290871).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28186)

  **Call shape [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28186):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4277c81cb894bd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28197)

  **Call shape [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28197):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc25afaabdd380c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28219)

  **Call shape [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28219):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26ec02615962639b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28208)

  **Call shape [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28208):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a583943cfc63ab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28230)

  **Call shape [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28230):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48f040743750322d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28152)

  **Call shape [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28152):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-198)

  Source: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_585c9fdc5a49fa5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28241)

  **Call shape [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28241):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8614e609e670469f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28252)

  **Call shape [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28252):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0bb63b174e980f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28163)

  **Call shape [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28163):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-212)

  Source: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67cb26c0d6c2de64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28263)

  **Call shape [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28263):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1ad37c830d5739a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28052)

  **Call shape [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28052):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8e447bcad59c5c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28063)

  **Call shape [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28063):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e83b2d16d33e357a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28074)

  **Call shape [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28074):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_201b8602c517d595).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28096)

  **Call shape [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28096):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c87a0c604cf82a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28085)

  **Call shape [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28085):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a14110a672df7ca7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28107)

  **Call shape [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28107):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b1bbf46a58e38d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28275)

  **Call shape [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L28275):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-205)

  Source: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e549f659607dadfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28118)

  **Call shape [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28118):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c302ac4cb9e1a77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28129)

  **Call shape [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28129):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d448f128c2005fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28286)

  **Call shape [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L28286):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-219)

  Source: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7b45e36b30f1d71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28140)

  **Call shape [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28140):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_033e9387b1a93a81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29190)

  **Call shape [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29190):**

  ```lm2
  document\dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-170)

  Source: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d78ec3df0e4ddb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29196)

  **Call shape [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29196):**

  ```lm2
  document\dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-140)

  Source: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b86a4433545359bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29208)

  **Call shape [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29208):**

  ```lm2
  document\dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-130)

  Source: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d54578bfff6911d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31591)

  **Call shape [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31591):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2842094c11291b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31602)

  **Call shape [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L31602):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13be4bffc367081e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_archive](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31613)

  **Call shape [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31613):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_398c693a057404de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_border](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31635)

  **Call shape [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L31635):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55ede9614fdf5094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_code](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31624)

  **Call shape [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L31624):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16950719823a6fa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_code_base](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31646)

  **Call shape [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L31646):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17f4bd675617e476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_code_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31567)

  **Call shape [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L31567):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-286)

  Source: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2be378bc177468d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_content_document](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126)

- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31657)

  **Call shape [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L31657):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0407533a87107d31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_data](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31554)

  **Call shape [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L31554):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-246)

  Source: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5c8ddff79c1b447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_declare](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31668)

  **Call shape [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L31668):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a60761464e4e066).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_height](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31520)

  **Call shape [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L31520):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-204)

  Source: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cfe511fbca34bd21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_hspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31679)

  **Call shape [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31679):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f512721edaa8532e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31690)

  **Call shape [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L31690):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c2c26b4e5336b81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_standby](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31531)

  **Call shape [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31531):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-232)

  Source: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d49732ad2012a1c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31701)

  **Call shape [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31701):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_259e17b97aa8432f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31712)

  **Call shape [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31712):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd53723288836a62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31542)

  **Call shape [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L31542):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-218)

  Source: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_545d02f402d0fe8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_vspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31723)

  **Call shape [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31723):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_320991ecd1590978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_width](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31376)

  **Call shape [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31376):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_da5db566effda1d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31387)

  **Call shape [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L31387):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4fb71d98ea3ce46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_archive](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31398)

  **Call shape [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L31398):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92469c796b6ff96d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_border](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31420)

  **Call shape [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L31420):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7215c826d99e40b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_code](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31409)

  **Call shape [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L31409):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47f2b12cf3e0f2c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_code_base](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31431)

  **Call shape [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L31431):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8254ee7065b1c4ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_code_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31442)

  **Call shape [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L31442):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e40494dda87b8690).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_data](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31364)

  **Call shape [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L31364):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-253)

  Source: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_977989ab3a244f45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_declare](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31453)

  **Call shape [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L31453):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d66c1efe398f7950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_height](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31735)

  **Call shape [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L31735):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-211)

  Source: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d43ed3cfdb9b044).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_hspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31464)

  **Call shape [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31464):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff4b325b906e02b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31475)

  **Call shape [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L31475):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f72ad3ccabdab38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_standby](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31746)

  **Call shape [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31746):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-239)

  Source: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46c8aed4972cfabc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31486)

  **Call shape [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31486):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_130cc9f7adec57be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31497)

  **Call shape [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L31497):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6cdd4867e13fad46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31757)

  **Call shape [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L31757):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-225)

  Source: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e894325f432c4106).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_vspace](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31508)

  **Call shape [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31508):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_083c827596cc8a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_set_width](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32222)

  **Call shape [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32222):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_686bb1682e00f2a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32233)

  **Call shape [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32233):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5e9f4f3c793d490).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32200)

  **Call shape [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32200):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff15db6b376d8f6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32211)

  **Call shape [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32211):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7bd58ba8e5fd4af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32188)

  **Call shape [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32188):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1fa0071ee2ee6958).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32155)

  **Call shape [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32155):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4a15f00f5a709c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32166)

  **Call shape [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32166):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d0c4450e4a2e349).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32177)

  **Call shape [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32177):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_248a8758a30142cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
